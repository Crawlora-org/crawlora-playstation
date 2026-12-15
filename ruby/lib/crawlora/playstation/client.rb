require "json"
require "net/http"
require "uri"

module Crawlora
  module Playstation
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"playstation-browse": {"bodyParam": null, "bodyRequired": false, "id": "playstation-browse", "method": "GET", "params": [{"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "description": "Repeatable facet:key filter taken from the grid facets, for example conceptGenres:ACTION or targetPlatforms:PS5. Values of one facet are OR-ed, different facets are AND-ed. Facet names: ageRating, conceptCompatibilityNotices, conceptGenres, conceptReleaseDate, productGenres, productReleaseDate, productVrCompatibility, storeDisplayClassification, targetPlatforms, webBasePrice", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "targetPlatforms:PS5"}, {"description": "Sort order; omit for the store default", "enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/playstation/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-category": {"bodyParam": null, "bodyRequired": false, "id": "playstation-category", "method": "GET", "params": [{"description": "Category UUID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "e7d3a34c-9a4a-4a94-a0d1-e42c94d0a3fb"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "description": "Repeatable facet:key filter taken from the grid facets, for example conceptGenres:ACTION or targetPlatforms:PS5. Values of one facet are OR-ed, different facets are AND-ed. Facet names: ageRating, conceptCompatibilityNotices, conceptGenres, conceptReleaseDate, productGenres, productReleaseDate, productVrCompatibility, storeDisplayClassification, targetPlatforms, webBasePrice", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "targetPlatforms:PS5"}, {"description": "Sort order; omit for the store default", "enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/playstation/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-concept": {"bodyParam": null, "bodyRequired": false, "id": "playstation-concept", "method": "GET", "params": [{"description": "Numeric PlayStation concept id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "10000237"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/concept", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-concept-reviews": {"bodyParam": null, "bodyRequired": false, "id": "playstation-concept-reviews", "method": "GET", "params": [{"description": "Numeric PlayStation concept id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "10002456"}, {"default": "us", "description": "Store country code (ISO)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 10, "description": "Reviews per page", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "latest", "description": "Sort order", "enum": ["latest", "oldest", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"description": "Filter to one star rating (1-5)", "in": "query", "maximum": 5, "minimum": 1, "name": "rating", "type": "integer"}], "path": "/playstation/concept/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["latest", "oldest", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "integer"}], "security": ["ApiKeyAuth"]}, "playstation-deals": {"bodyParam": null, "bodyRequired": false, "id": "playstation-deals", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-latest": {"bodyParam": null, "bodyRequired": false, "id": "playstation-latest", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/latest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-page": {"bodyParam": null, "bodyRequired": false, "id": "playstation-page", "method": "GET", "params": [{"description": "Merchandising page alias", "in": "query", "name": "alias", "required": true, "type": "string", "x-example": "collections"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "alias", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-product": {"bodyParam": null, "bodyRequired": false, "id": "playstation-product", "method": "GET", "params": [{"description": "PlayStation product id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "UP0001-PPSA01491_00-GAME000000000000"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-search": {"bodyParam": null, "bodyRequired": false, "id": "playstation-search", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "god of war"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 24, "description": "Results per page (max 48)", "in": "query", "name": "page_size", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-suggest": {"bodyParam": null, "bodyRequired": false, "id": "playstation-suggest", "method": "GET", "params": [{"description": "Search term (partial or full)", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "god of war"}, {"default": 5, "description": "Maximum number of suggestions to return (max 20)", "in": "query", "name": "limit", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["playstation-browse", "playstation-category", "playstation-concept", "playstation-concept-reviews", "playstation-deals", "playstation-latest", "playstation-page", "playstation-product", "playstation-search", "playstation-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-playstation-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-browse', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-category', params, response_type: response_type)
      end
      define_method('concept') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-concept', params, response_type: response_type)
      end
      define_method('concept_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-concept-reviews', params, response_type: response_type)
      end
      define_method('deals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-deals', params, response_type: response_type)
      end
      define_method('latest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-latest', params, response_type: response_type)
      end
      define_method('page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-page', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-product', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('playstation-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
