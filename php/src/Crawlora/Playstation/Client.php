<?php

declare(strict_types=1);

namespace Crawlora\Playstation;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'playstation';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["playstation-browse", "playstation-category", "playstation-concept", "playstation-concept-reviews", "playstation-deals", "playstation-latest", "playstation-page", "playstation-product", "playstation-search", "playstation-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"playstation-browse": {"bodyParam": null, "bodyRequired": false, "id": "playstation-browse", "method": "GET", "params": [{"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "description": "Repeatable facet:key filter taken from the grid facets, for example conceptGenres:ACTION or targetPlatforms:PS5. Values of one facet are OR-ed, different facets are AND-ed. Facet names: ageRating, conceptCompatibilityNotices, conceptGenres, conceptReleaseDate, productGenres, productReleaseDate, productVrCompatibility, storeDisplayClassification, targetPlatforms, webBasePrice", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "targetPlatforms:PS5"}, {"description": "Sort order; omit for the store default", "enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/playstation/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-category": {"bodyParam": null, "bodyRequired": false, "id": "playstation-category", "method": "GET", "params": [{"description": "Category UUID", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "e7d3a34c-9a4a-4a94-a0d1-e42c94d0a3fb"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "description": "Repeatable facet:key filter taken from the grid facets, for example conceptGenres:ACTION or targetPlatforms:PS5. Values of one facet are OR-ed, different facets are AND-ed. Facet names: ageRating, conceptCompatibilityNotices, conceptGenres, conceptReleaseDate, productGenres, productReleaseDate, productVrCompatibility, storeDisplayClassification, targetPlatforms, webBasePrice", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "targetPlatforms:PS5"}, {"description": "Sort order; omit for the store default", "enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "path": "/playstation/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "filter", "type": "array"}, {"enum": ["release_date_desc", "release_date_asc", "price_asc", "price_desc", "name_asc", "name_desc"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-concept": {"bodyParam": null, "bodyRequired": false, "id": "playstation-concept", "method": "GET", "params": [{"description": "Numeric PlayStation concept id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "10000237"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/concept", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-concept-reviews": {"bodyParam": null, "bodyRequired": false, "id": "playstation-concept-reviews", "method": "GET", "params": [{"description": "Numeric PlayStation concept id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "10002456"}, {"default": "us", "description": "Store country code (ISO)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}, {"default": 1, "description": "1-based page number", "in": "query", "maximum": 10000, "minimum": 1, "name": "page", "type": "integer"}, {"default": 10, "description": "Reviews per page", "in": "query", "maximum": 100, "minimum": 1, "name": "page_size", "type": "integer"}, {"default": "latest", "description": "Sort order", "enum": ["latest", "oldest", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"description": "Filter to one star rating (1-5)", "in": "query", "maximum": 5, "minimum": 1, "name": "rating", "type": "integer"}], "path": "/playstation/concept/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["latest", "oldest", "helpful"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "integer"}], "security": ["ApiKeyAuth"]}, "playstation-deals": {"bodyParam": null, "bodyRequired": false, "id": "playstation-deals", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-latest": {"bodyParam": null, "bodyRequired": false, "id": "playstation-latest", "method": "GET", "params": [{"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/latest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-page": {"bodyParam": null, "bodyRequired": false, "id": "playstation-page", "method": "GET", "params": [{"description": "Merchandising page alias", "in": "query", "name": "alias", "required": true, "type": "string", "x-example": "collections"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "alias", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-product": {"bodyParam": null, "bodyRequired": false, "id": "playstation-product", "method": "GET", "params": [{"description": "PlayStation product id", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "UP0001-PPSA01491_00-GAME000000000000"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-search": {"bodyParam": null, "bodyRequired": false, "id": "playstation-search", "method": "GET", "params": [{"description": "Search term", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "god of war"}, {"default": 1, "description": "1-based page number", "in": "query", "name": "page", "type": "integer"}, {"default": 24, "description": "Results per page (max 48)", "in": "query", "name": "page_size", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}, "playstation-suggest": {"bodyParam": null, "bodyRequired": false, "id": "playstation-suggest", "method": "GET", "params": [{"description": "Search term (partial or full)", "in": "query", "name": "term", "required": true, "type": "string", "x-example": "god of war"}, {"default": 5, "description": "Maximum number of suggestions to return (max 20)", "in": "query", "name": "limit", "type": "integer"}, {"default": "us", "description": "Store country code (ISO, selects currency)", "in": "query", "name": "cc", "type": "string"}, {"default": "en", "description": "Language code", "in": "query", "name": "l", "type": "string"}], "path": "/playstation/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cc", "type": "string"}, {"in": "query", "name": "l", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-playstation-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-browse", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-category", $params, $responseType);
    }
    public function concept(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-concept", $params, $responseType);
    }
    public function concept_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-concept-reviews", $params, $responseType);
    }
    public function deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-deals", $params, $responseType);
    }
    public function latest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-latest", $params, $responseType);
    }
    public function page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-page", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-product", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-search", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("playstation-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
