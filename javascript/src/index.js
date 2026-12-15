import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PlayStationClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-playstation-js/0.1.0" });
    this["browse"] = (...args) => this.request("playstation-browse", ...args);
    this["category"] = (...args) => this.request("playstation-category", ...args);
    this["concept"] = (...args) => this.request("playstation-concept", ...args);
    this["conceptReviews"] = (...args) => this.request("playstation-concept-reviews", ...args);
    this["deals"] = (...args) => this.request("playstation-deals", ...args);
    this["latest"] = (...args) => this.request("playstation-latest", ...args);
    this["page"] = (...args) => this.request("playstation-page", ...args);
    this["product"] = (...args) => this.request("playstation-product", ...args);
    this["search"] = (...args) => this.request("playstation-search", ...args);
    this["suggest"] = (...args) => this.request("playstation-suggest", ...args);
  }
}

export { PlayStationClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PlayStationClient;
