// make_docx.js: a book's MANUSCRIPT.md -> MANUSCRIPT.docx
// Part of the Book Framework. One copy serves every book.
//
//     npm install                     (once, inside book-framework/)
//     node book-framework/tools/make_docx.js books/<slug>     (from writer-space)
//     node ../../book-framework/tools/make_docx.js            (from inside a book)
//
// The look comes in three layers, each overriding the one before:
//   1. DEFAULTS below: standard manuscript format, what agents and editors expect
//   2. _writer/manuscript-style.json: the writer's own preferences, for every book
//   3. the "docx" section of the book's book.config.json: this book only
// A frozen (locked) book carries layers 1 and 2 copied into its own config.
//
// Every paragraph carries a named Word style (Body, Dialogue, Scene Break,
// Dedication, Title Page, Footnote Text; Heading 1 for parts, Heading 2 for
// chapters) and no local formatting, so a layout program such as InDesign can
// map each style one-to-one onto its own paragraph styles when the file is placed.
//
// Footnotes: `[^n]` becomes a real Word footnote reference and the `[^n]: text`
// definitions go to the Word footnote store. Source numbers are kept as ids so
// a mismatch is reported rather than silently renumbered.
//
// Only overwrite the docx when Word is closed and every tracked change in the
// previous review copy has been picked up.
const fs = require("fs");
const path = require("path");
const {
    Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, PageBreak,
    FootnoteReferenceRun, Header, PageNumber,
} = require("docx");

// ------------------------------ locate the book -------------------------------
const BOOK = path.resolve(process.argv[2] || process.cwd());
const CONFIG_PATH = path.join(BOOK, "book.config.json");
if (!fs.existsSync(CONFIG_PATH)) {
    console.error(`ERROR: no book.config.json in ${BOOK}`);
    process.exit(1);
}
const frozen = path.join(BOOK, "tools", "make_docx.js");
if (fs.existsSync(frozen) && path.resolve(frozen) !== path.resolve(__filename)) {
    console.error(`This book is frozen (locked) and carries its own tools.\n` +
                  `Build it with: node ${path.relative(process.cwd(), frozen)} ${path.relative(process.cwd(), BOOK)}`);
    process.exit(1);
}

// ------------------------------ configuration ---------------------------------
// Layer 1: standard manuscript format.
const DEFAULTS = {
    font: "Times New Roman",    // body + headings font
    body_size: 24,              // half-points: 24 = 12pt
    h1_size: 28,                // part titles      (14pt)
    h2_size: 28,                // chapter titles   (14pt)
    title_size: 36,             // book title       (18pt)
    footnote_size: 20,          // footnote text    (10pt)
    page_block_size: 24,        // dedication / epigraph text (12pt)
    page_block_drop: 3600,      // twips of space above a dedication / epigraph
    first_line_indent: 720,     // twips; 720 = 0.5 inch; 0 = no paragraph indent
    line_spacing: 480,          // 240 = single, 312 = 1.3, 480 = double
    justify: false,             // ragged right is the manuscript standard
    dialogue_mark: "—",    // paragraphs opening with this use the Dialogue style
    dialogue_indent: false,     // true = dialogue indented like body text
    scene_break_markers: ["***", "---", "\\*\\*\\*", "#"],
    scene_break_glyph: "#",
    running_header: "",         // e.g. "Surname / TITLE": top right of every page but the first, followed by " / page"
    input: "MANUSCRIPT.md",
    output: "MANUSCRIPT.docx",
};
function readJson(p) {
    try { return JSON.parse(fs.readFileSync(p, "utf8")); } catch (e) { return null; }
}
function clean(o) {
    const out = {};
    for (const [k, v] of Object.entries(o || {})) if (!k.startsWith("_")) out[k] = v;
    return out;
}
const bookCfg = readJson(CONFIG_PATH);
// Layer 2: the writer's style, unless the book is frozen with its own snapshot.
const writerPath = path.join(BOOK, "..", "..", "_writer", "manuscript-style.json");
const writerStyle = bookCfg.frozen_at ? {} : clean(readJson(writerPath));
// Layer 3: the book.
const D = { ...DEFAULTS, ...writerStyle, ...clean(bookCfg.docx) };

const md = fs.readFileSync(path.join(BOOK, D.input), "utf8");
const lines = md.split("\n");

// blank-line separated paragraphs, heading markers preserved
const rawBlocks = [];
let cur = [];
for (const ln of lines) {
    if (ln.trim() === "") { if (cur.length) { rawBlocks.push(cur.join(" ").trim()); cur = []; } }
    else cur.push(ln);
}
if (cur.length) rawBlocks.push(cur.join(" ").trim());

// ---- pass 1: lift footnote definitions out of the flow ----------------------
const FOOTNOTE_DEF = /^\[\^(\d+)\]:\s*([\s\S]+)$/;
const footnoteText = new Map();   // id -> definition text
const duplicateDefs = [];
const blocks = [];
for (const b of rawBlocks) {
    const m = b.match(FOOTNOTE_DEF);
    if (m) {
        const id = parseInt(m[1], 10);
        if (footnoteText.has(id)) duplicateDefs.push(id);
        footnoteText.set(id, m[2].trim());
    } else {
        blocks.push(b);
    }
}

const referenced = new Set();
const missingDefs = new Set();

// inline **bold** / *italic* / [^n] tokenizer. Recursive, so a reference or an
// emphasis nested inside emphasis survives.
function runs(text, base = {}) {
    const out = [];
    const re = /(\*\*[^*]+\*\*|\*[^*]+\*|\[\^(\d+)\])/g;
    let last = 0, m;
    while ((m = re.exec(text)) !== null) {
        if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
        const tok = m[0];
        if (tok.startsWith("**")) {
            out.push(...runs(tok.slice(2, -2), { ...base, bold: true }));
        } else if (tok.startsWith("*")) {
            out.push(...runs(tok.slice(1, -1), { ...base, italics: true }));
        } else {
            const id = parseInt(m[2], 10);
            if (footnoteText.has(id)) {
                referenced.add(id);
                out.push(new FootnoteReferenceRun(id));
            } else {
                missingDefs.add(id);
                out.push(new TextRun({ text: tok, ...base }));
            }
        }
        last = m.index + tok.length;
    }
    if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
    return out;
}

// ---- named styles -------------------------------------------------------------
const BODY_ALIGN = D.justify ? AlignmentType.JUSTIFIED : AlignmentType.LEFT;
const paragraphStyles = [
    { id: "Body", name: "Body", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: D.body_size },
      paragraph: { alignment: BODY_ALIGN, spacing: { after: 120, line: D.line_spacing },
                   indent: D.first_line_indent ? { firstLine: D.first_line_indent } : undefined } },
    { id: "Dialogue", name: "Dialogue", basedOn: "Body", quickFormat: true,
      run: { font: D.font, size: D.body_size },
      paragraph: { alignment: BODY_ALIGN, spacing: { after: 120, line: D.line_spacing },
                   indent: (D.dialogue_indent && D.first_line_indent) ? { firstLine: D.first_line_indent } : { firstLine: 0 } } },
    { id: "SceneBreak", name: "Scene Break", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: D.body_size },
      paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 240, after: 240, line: D.line_spacing } } },
    { id: "Dedication", name: "Dedication", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: D.page_block_size },
      paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 160, after: 160 } } },
    { id: "TitlePage", name: "Title Page", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: 32 },
      paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 600 } } },
    { id: "BookTitle", name: "Book Title", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: D.title_size, bold: true },
      paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 4000 } } },
    { id: "FootnoteBody", name: "Footnote Body", basedOn: "Normal", quickFormat: true,
      run: { font: D.font, size: D.footnote_size },
      paragraph: { alignment: BODY_ALIGN, spacing: { after: 40, line: 240 } } },
];

// ---- pass 2: the document flow ----------------------------------------------
const children = [];
// mode: "title" = the title page, "page" = a standalone centered page
// (dedication, epigraph), "body" = the manuscript itself.
let seenTitle = false, mode = "body", pageStart = false;

for (const b of blocks) {
    if (b.startsWith("# ")) {
        const t = b.slice(2).trim();
        if (!seenTitle) {
            seenTitle = true; mode = "title";
            children.push(new Paragraph({ style: "BookTitle", children: runs(t) }));
            continue;
        }
        mode = "body";
        children.push(new Paragraph({
            heading: HeadingLevel.HEADING_1, alignment: AlignmentType.CENTER,
            pageBreakBefore: true, spacing: { before: 2400, after: 480 }, children: runs(t),
        }));
        continue;
    }

    if (b.startsWith("## ")) {
        const t = b.slice(3).trim();
        mode = "body";   // a chapter heading ends the front matter too
        children.push(new Paragraph({
            heading: HeadingLevel.HEADING_2, alignment: AlignmentType.CENTER,
            pageBreakBefore: true, spacing: { before: 1600, after: 400 }, children: runs(t),
        }));
        continue;
    }

    // explicit page break: opens a standalone centered page (dedication, epigraph)
    if (b === "\\newpage") {
        children.push(new Paragraph({ children: [new PageBreak()] }));
        mode = "page"; pageStart = true;
        continue;
    }

    // a standalone centered page: every block until the next heading
    if (mode === "page") {
        if (pageStart) {
            children.push(new Paragraph({ style: "Dedication", spacing: { before: D.page_block_drop }, children: [] }));
            pageStart = false;
        }
        children.push(new Paragraph({ style: "Dedication", children: runs(b) }));
        continue;
    }

    // title page: subtitle and author line
    if (mode === "title") {
        children.push(new Paragraph({ style: "TitlePage", children: runs(b) }));
        continue;
    }

    if (D.scene_break_markers.includes(b)) {
        children.push(new Paragraph({ style: "SceneBreak", children: [new TextRun({ text: D.scene_break_glyph })] }));
        continue;
    }

    const isDialogue = D.dialogue_mark && b.startsWith(D.dialogue_mark);
    children.push(new Paragraph({ style: isDialogue ? "Dialogue" : "Body", children: runs(b) }));
}

// ---- the footnote store ------------------------------------------------------
const footnotes = {};
for (const id of [...referenced].sort((a, b) => a - b)) {
    footnotes[id] = {
        children: [new Paragraph({ style: "FootnoteBody", children: runs(footnoteText.get(id)) })],
    };
}
const orphanDefs = [...footnoteText.keys()].filter((id) => !referenced.has(id)).sort((a, b) => a - b);

const doc = new Document({
    styles: {
        default: {
            document: { run: { font: D.font, size: D.body_size } },
            heading1: { run: { font: D.font, size: D.h1_size, bold: true, color: "000000" } },
            heading2: { run: { font: D.font, size: D.h2_size, bold: true, color: "000000" } },
        },
        paragraphStyles,
    },
    footnotes,
    sections: [D.running_header ? {
        properties: { titlePage: true },
        headers: {
            first: new Header({ children: [new Paragraph({ children: [] })] }),
            default: new Header({ children: [new Paragraph({
                alignment: AlignmentType.RIGHT,
                children: [new TextRun({ font: D.font, size: D.body_size, children: [D.running_header + " / ", PageNumber.CURRENT] })],
            })] }),
        },
        children,
    } : { properties: {}, children }],
});

Packer.toBuffer(doc).then((buf) => {
    fs.writeFileSync(path.join(BOOK, D.output), buf);
    const layers = ["standard manuscript"];
    if (Object.keys(writerStyle).length) layers.push("_writer/manuscript-style.json");
    if (Object.keys(clean(bookCfg.docx)).length) layers.push("book.config.json docx");
    console.log("OK docx:", path.relative(process.cwd(), path.join(BOOK, D.output)), buf.length, "bytes");
    console.log("Look:", layers.join(" < "), `| ${D.font}, scene break ${D.scene_break_glyph}`);
    console.log("Footnotes: definitions", footnoteText.size,
                "| referenced", referenced.size,
                "| written as Word footnotes", Object.keys(footnotes).length);
    const problems = [];
    if (missingDefs.size) problems.push(`references with no definition (left as literal text): ${[...missingDefs].sort((a, b) => a - b).join(", ")}`);
    if (orphanDefs.length) problems.push(`definitions never referenced (dropped): ${orphanDefs.join(", ")}`);
    if (duplicateDefs.length) problems.push(`duplicate definitions (last one wins): ${duplicateDefs.join(", ")}`);
    console.log("PROBLEMS (footnotes):", problems.length ? "" : "none");
    for (const p of problems) console.log("  " + p);
    if (problems.length) process.exitCode = 1;
});
