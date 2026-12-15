import { VKClient } from "../src/index.js";

const client = new VKClient({ apiKey: "test-key" });
void client.articles({"owner_id": 1});
void client.request("vk-articles", {"owner_id": 1});
const streamResponse: Promise<Response> = client.request("vk-articles", {"owner_id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("vk-articles", {"owner_id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.articles({"owner_id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("vk-articles", {"owner_id": 1, "count": 1, "offset": 1, "lang": "ru"}, { responseType: "text" });
const rawText: Promise<string> = client.request("vk-articles", {"owner_id": 1}, { responseType: "text" });
void rawText;


void client.apps();
void client.request("vk-apps");
// @ts-expect-error The selected operation requires its documented params.
void client.articles();
