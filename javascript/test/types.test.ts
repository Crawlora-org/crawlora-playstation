import { PlayStationClient } from "../src/index.js";

const client = new PlayStationClient({ apiKey: "test-key" });
void client.category({"id": "sample"});
void client.request("playstation-category", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("playstation-category", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("playstation-category", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("playstation-category", {"id": "sample", "page": 1, "cc": "sample", "l": "sample", "filter": ["sample"], "sort": "release_date_desc"}, { responseType: "text" });
const rawText: Promise<string> = client.request("playstation-category", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.browse();
void client.request("playstation-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.category();
