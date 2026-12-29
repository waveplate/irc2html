import { readFileSync } from "node:fs";
import { toHtml, toHtmlDocument } from "../src/html-renderer.js";

const { text, document, options } = JSON.parse(readFileSync(0, "utf8"));
const render = document ? toHtmlDocument : toHtml;
process.stdout.write(render(text, options));
