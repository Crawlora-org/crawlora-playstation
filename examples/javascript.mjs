import { PlayStationClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PlayStationClient({ apiKey });

  const search = await client.search({ term: "Gran Turismo", cc: "US", l: "en" });
  console.log("search", search);
  const deals = await client.deals({ cc: "US", l: "en" });
  console.log("deals", deals);
