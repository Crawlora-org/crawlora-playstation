from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPlaystationSuggestResponseDoc = TypedDict('ModelPlaystationSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationSuggestResponse = TypedDict('ModelPlaystationSuggestResponse', {
    'cc': NotRequired[str],
    'items': NotRequired[list[ModelPlaystationSuggestItem]],
    'l': NotRequired[str],
    'source_url': NotRequired[str],
    'term': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPlaystationSuggestItem = TypedDict('ModelPlaystationSuggestItem', {
    'classification': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[ModelPlaystationMedia],
    'name': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[ModelPlaystationSuggestPrice],
    'publisher': NotRequired[str],
    'release_date': NotRequired[str],
    'short_name': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelPlaystationSuggestPrice = TypedDict('ModelPlaystationSuggestPrice', {
    'display': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelPlaystationMedia = TypedDict('ModelPlaystationMedia', {
    'role': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPlaystationSearchResponseDoc = TypedDict('ModelPlaystationSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationSearchResponse = TypedDict('ModelPlaystationSearchResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelPlaystationStoreItem]],
    'next_page': NotRequired[int],
    'page_info': NotRequired[ModelPlaystationPageInfo],
    'source_url': NotRequired[str],
    'term': NotRequired[str],
}, total=False)

ModelPlaystationPageInfo = TypedDict('ModelPlaystationPageInfo', {
    'is_last': NotRequired[bool],
    'offset': NotRequired[int],
    'size': NotRequired[int],
    'total_count': NotRequired[int],
}, total=False)

ModelPlaystationStoreItem = TypedDict('ModelPlaystationStoreItem', {
    'classification': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'kind': NotRequired[str],
    'media': NotRequired[list[ModelPlaystationMedia]],
    'name': NotRequired[str],
    'np_title_id': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[ModelPlaystationListPrice],
}, total=False)

ModelPlaystationListPrice = TypedDict('ModelPlaystationListPrice', {
    'base_price': NotRequired[str],
    'discount_text': NotRequired[str],
    'discounted_price': NotRequired[str],
    'is_exclusive': NotRequired[bool],
    'is_free': NotRequired[bool],
    'is_tied_to_subscription': NotRequired[bool],
    'service_branding': NotRequired[list[str]],
    'upsell_service_branding': NotRequired[list[str]],
    'upsell_text': NotRequired[str],
}, total=False)

ModelPlaystationProductResponseDoc = TypedDict('ModelPlaystationProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationProductDetail],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationProductDetail = TypedDict('ModelPlaystationProductDetail', {
    'classification': NotRequired[str],
    'concept_id': NotRequired[str],
    'content_rating': NotRequired[ModelPlaystationContentRating],
    'edition_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'media': NotRequired[list[ModelPlaystationMedia]],
    'name': NotRequired[str],
    'np_title_id': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[ModelPlaystationDetailPrice],
    'publisher': NotRequired[str],
    'release_date': NotRequired[str],
    'screen_languages': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'spoken_languages': NotRequired[list[str]],
    'star_rating': NotRequired[ModelPlaystationStarRating],
    'type': NotRequired[str],
}, total=False)

ModelPlaystationStarRating = TypedDict('ModelPlaystationStarRating', {
    'average': NotRequired[float],
    'count': NotRequired[int],
    'distribution': NotRequired[list[ModelPlaystationStarRatingCount]],
}, total=False)

ModelPlaystationStarRatingCount = TypedDict('ModelPlaystationStarRatingCount', {
    'percent': NotRequired[int],
    'stars': NotRequired[int],
}, total=False)

ModelPlaystationDetailPrice = TypedDict('ModelPlaystationDetailPrice', {
    'applicability': NotRequired[str],
    'base_price': NotRequired[str],
    'base_price_value': NotRequired[int],
    'currency_code': NotRequired[str],
    'discount_text': NotRequired[str],
    'discounted_price': NotRequired[str],
    'discounted_value': NotRequired[int],
    'end_time': NotRequired[str],
    'is_exclusive': NotRequired[bool],
    'is_free': NotRequired[bool],
    'is_tied_to_subscription': NotRequired[bool],
    'service_branding': NotRequired[list[str]],
    'upsell_text': NotRequired[str],
}, total=False)

ModelPlaystationContentRating = TypedDict('ModelPlaystationContentRating', {
    'authority': NotRequired[str],
    'description': NotRequired[str],
    'descriptors': NotRequired[list[str]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPlaystationMerchResponseDoc = TypedDict('ModelPlaystationMerchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationMerchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationMerchResponse = TypedDict('ModelPlaystationMerchResponse', {
    'collections': NotRequired[list[ModelPlaystationCollectionLink]],
    'count': NotRequired[int],
    'items': NotRequired[list[ModelPlaystationStoreItem]],
    'sections': NotRequired[list[ModelPlaystationSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelPlaystationSection = TypedDict('ModelPlaystationSection', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelPlaystationStoreItem]],
    'name': NotRequired[str],
}, total=False)

ModelPlaystationCollectionLink = TypedDict('ModelPlaystationCollectionLink', {
    'category_id': NotRequired[str],
    'link_type': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelPlaystationConceptReviewsResponseDoc = TypedDict('ModelPlaystationConceptReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationConceptReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationConceptReviewsResponse = TypedDict('ModelPlaystationConceptReviewsResponse', {
    'concept_id': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'name': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'rating': NotRequired[int],
    'returned': NotRequired[int],
    'reviews': NotRequired[list[ModelPlaystationConceptReview]],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'star_rating': NotRequired[ModelPlaystationStarRating],
    'total_count': NotRequired[int],
}, total=False)

ModelPlaystationConceptReview = TypedDict('ModelPlaystationConceptReview', {
    'author': NotRequired[ModelPlaystationReviewAuthor],
    'comment': NotRequired[str],
    'edition_name': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'helpful_count': NotRequired[int],
    'id': NotRequired[str],
    'is_spoiler': NotRequired[bool],
    'last_updated': NotRequired[str],
    'product_name': NotRequired[str],
    'rating': NotRequired[int],
    'title': NotRequired[str],
}, total=False)

ModelPlaystationReviewAuthor = TypedDict('ModelPlaystationReviewAuthor', {
    'avatar_url': NotRequired[str],
    'is_officially_verified': NotRequired[bool],
    'is_ps_plus_subscriber': NotRequired[bool],
    'online_id': NotRequired[str],
}, total=False)

ModelPlaystationConceptResponseDoc = TypedDict('ModelPlaystationConceptResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationConceptDetail],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationConceptDetail = TypedDict('ModelPlaystationConceptDetail', {
    'add_ons': NotRequired[list[ModelPlaystationAddOn]],
    'content_rating': NotRequired[ModelPlaystationContentRating],
    'default_product_id': NotRequired[str],
    'description': NotRequired[str],
    'editions': NotRequired[list[ModelPlaystationEdition]],
    'extras': NotRequired[dict[str, Any]],
    'genres': NotRequired[list[str]],
    'id': NotRequired[str],
    'invariant_name': NotRequired[str],
    'media': NotRequired[list[ModelPlaystationMedia]],
    'name': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[ModelPlaystationDetailPrice],
    'publisher': NotRequired[str],
    'release_date': NotRequired[str],
    'source_url': NotRequired[str],
    'star_rating': NotRequired[ModelPlaystationStarRating],
}, total=False)

ModelPlaystationEdition = TypedDict('ModelPlaystationEdition', {
    'classification': NotRequired[str],
    'name': NotRequired[str],
    'platforms': NotRequired[list[str]],
    'price': NotRequired[ModelPlaystationDetailPrice],
    'product_id': NotRequired[str],
}, total=False)

ModelPlaystationAddOn = TypedDict('ModelPlaystationAddOn', {
    'classification': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[ModelPlaystationDetailPrice],
    'product_id': NotRequired[str],
}, total=False)

ModelPlaystationGridResponseDoc = TypedDict('ModelPlaystationGridResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPlaystationGridResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPlaystationGridResponse = TypedDict('ModelPlaystationGridResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'facets': NotRequired[list[ModelPlaystationFacet]],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelPlaystationStoreItem]],
    'name': NotRequired[str],
    'next_page': NotRequired[int],
    'page_info': NotRequired[ModelPlaystationPageInfo],
    'source_url': NotRequired[str],
}, total=False)

ModelPlaystationFacet = TypedDict('ModelPlaystationFacet', {
    'display_name': NotRequired[str],
    'name': NotRequired[str],
    'values': NotRequired[list[ModelPlaystationFacetValue]],
}, total=False)

ModelPlaystationFacetValue = TypedDict('ModelPlaystationFacetValue', {
    'count': NotRequired[int],
    'display_name': NotRequired[str],
    'key': NotRequired[str],
}, total=False)

PlaystationBrowseResponse = ModelPlaystationGridResponseDoc
PlaystationBrowseParams = TypedDict('PlaystationBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationCategoryResponse = ModelPlaystationGridResponseDoc
PlaystationCategoryParams = TypedDict('PlaystationCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationConceptResponse = ModelPlaystationConceptResponseDoc
PlaystationConceptParams = TypedDict('PlaystationConceptParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationConceptReviewsResponse = ModelPlaystationConceptReviewsResponseDoc
PlaystationConceptReviewsParams = TypedDict('PlaystationConceptReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['latest', 'oldest', 'helpful']],
    'rating': NotRequired[int],
}, total=False)

PlaystationDealsResponse = ModelPlaystationMerchResponseDoc
PlaystationDealsParams = TypedDict('PlaystationDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationLatestResponse = ModelPlaystationMerchResponseDoc
PlaystationLatestParams = TypedDict('PlaystationLatestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationPageResponse = ModelPlaystationMerchResponseDoc
PlaystationPageParams = TypedDict('PlaystationPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'alias': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationProductResponse = ModelPlaystationProductResponseDoc
PlaystationProductParams = TypedDict('PlaystationProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSearchResponse = ModelPlaystationSearchResponseDoc
PlaystationSearchParams = TypedDict('PlaystationSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSuggestResponse = ModelPlaystationSuggestResponseDoc
PlaystationSuggestParams = TypedDict('PlaystationSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'limit': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

class PlaystationGroup:
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseDefaultParams]) -> PlaystationBrowseResponse: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryDefaultParams]) -> PlaystationCategoryResponse: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptStreamParams]) -> BinaryIO: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptTextResponseParams]) -> str: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptDefaultParams]) -> PlaystationConceptResponse: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsTextResponseParams]) -> str: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsDefaultParams]) -> PlaystationConceptReviewsResponse: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsDefaultParams]) -> PlaystationDealsResponse: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestStreamParams]) -> BinaryIO: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestTextResponseParams]) -> str: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestDefaultParams]) -> PlaystationLatestResponse: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageDefaultParams]) -> PlaystationPageResponse: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductDefaultParams]) -> PlaystationProductResponse: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchDefaultParams]) -> PlaystationSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestDefaultParams]) -> PlaystationSuggestResponse: ...

OperationId = Literal[
    'playstation-browse',
    'playstation-category',
    'playstation-concept',
    'playstation-concept-reviews',
    'playstation-deals',
    'playstation-latest',
    'playstation-page',
    'playstation-product',
    'playstation-search',
    'playstation-suggest',
]

class CrawloraClient:
    playstation: PlaystationGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-browse'],
        params: PlaystationBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-category'],
        params: PlaystationCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-concept'],
        params: PlaystationConceptParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationConceptResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-concept-reviews'],
        params: PlaystationConceptReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationConceptReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-deals'],
        params: PlaystationDealsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-latest'],
        params: PlaystationLatestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationLatestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-page'],
        params: PlaystationPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-product'],
        params: PlaystationProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-search'],
        params: PlaystationSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['playstation-suggest'],
        params: PlaystationSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-browse'],
        params: PlaystationBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-category'],
        params: PlaystationCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-concept'],
        params: PlaystationConceptParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationConceptResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-concept-reviews'],
        params: PlaystationConceptReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationConceptReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-deals'],
        params: PlaystationDealsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-latest'],
        params: PlaystationLatestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationLatestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-page'],
        params: PlaystationPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-product'],
        params: PlaystationProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-search'],
        params: PlaystationSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['playstation-suggest'],
        params: PlaystationSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PlaystationSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PlayStationClient(CrawloraClient):
    def __enter__(self) -> PlayStationClient: ...
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[PlaystationBrowseDefaultParams]) -> PlaystationBrowseResponse: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[PlaystationCategoryDefaultParams]) -> PlaystationCategoryResponse: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptStreamParams]) -> BinaryIO: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptTextResponseParams]) -> str: ...
    @overload
    def concept(self, **params: Unpack[PlaystationConceptDefaultParams]) -> PlaystationConceptResponse: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsTextResponseParams]) -> str: ...
    @overload
    def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsDefaultParams]) -> PlaystationConceptReviewsResponse: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsStreamParams]) -> BinaryIO: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsTextResponseParams]) -> str: ...
    @overload
    def deals(self, **params: Unpack[PlaystationDealsDefaultParams]) -> PlaystationDealsResponse: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestStreamParams]) -> BinaryIO: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestTextResponseParams]) -> str: ...
    @overload
    def latest(self, **params: Unpack[PlaystationLatestDefaultParams]) -> PlaystationLatestResponse: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[PlaystationPageDefaultParams]) -> PlaystationPageResponse: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[PlaystationProductDefaultParams]) -> PlaystationProductResponse: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PlaystationSearchDefaultParams]) -> PlaystationSearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[PlaystationSuggestDefaultParams]) -> PlaystationSuggestResponse: ...

class AsyncPlayStationClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPlayStationClient: ...
    playstation: _AsyncPlaystationGroup
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseDefaultParams]) -> PlaystationBrowseResponse: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryDefaultParams]) -> PlaystationCategoryResponse: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptStreamParams]) -> BinaryIO: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptTextResponseParams]) -> str: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptDefaultParams]) -> PlaystationConceptResponse: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsTextResponseParams]) -> str: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsDefaultParams]) -> PlaystationConceptReviewsResponse: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsDefaultParams]) -> PlaystationDealsResponse: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestStreamParams]) -> BinaryIO: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestTextResponseParams]) -> str: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestDefaultParams]) -> PlaystationLatestResponse: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageDefaultParams]) -> PlaystationPageResponse: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductDefaultParams]) -> PlaystationProductResponse: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchDefaultParams]) -> PlaystationSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestDefaultParams]) -> PlaystationSuggestResponse: ...

class _AsyncPlaystationGroup:
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[PlaystationBrowseDefaultParams]) -> PlaystationBrowseResponse: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[PlaystationCategoryDefaultParams]) -> PlaystationCategoryResponse: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptStreamParams]) -> BinaryIO: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptTextResponseParams]) -> str: ...
    @overload
    async def concept(self, **params: Unpack[PlaystationConceptDefaultParams]) -> PlaystationConceptResponse: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsTextResponseParams]) -> str: ...
    @overload
    async def concept_reviews(self, **params: Unpack[PlaystationConceptReviewsDefaultParams]) -> PlaystationConceptReviewsResponse: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsTextResponseParams]) -> str: ...
    @overload
    async def deals(self, **params: Unpack[PlaystationDealsDefaultParams]) -> PlaystationDealsResponse: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestStreamParams]) -> BinaryIO: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestTextResponseParams]) -> str: ...
    @overload
    async def latest(self, **params: Unpack[PlaystationLatestDefaultParams]) -> PlaystationLatestResponse: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[PlaystationPageDefaultParams]) -> PlaystationPageResponse: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[PlaystationProductDefaultParams]) -> PlaystationProductResponse: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PlaystationSearchDefaultParams]) -> PlaystationSearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[PlaystationSuggestDefaultParams]) -> PlaystationSuggestResponse: ...

PlaystationBrowseDefaultParams = TypedDict('PlaystationBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationBrowseTextResponseParams = TypedDict('PlaystationBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationBrowseStreamParams = TypedDict('PlaystationBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationCategoryDefaultParams = TypedDict('PlaystationCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationCategoryTextResponseParams = TypedDict('PlaystationCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationCategoryStreamParams = TypedDict('PlaystationCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'filter': NotRequired[list[str]],
    'sort': NotRequired[Literal['release_date_desc', 'release_date_asc', 'price_asc', 'price_desc', 'name_asc', 'name_desc']],
}, total=False)

PlaystationConceptDefaultParams = TypedDict('PlaystationConceptDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationConceptTextResponseParams = TypedDict('PlaystationConceptTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationConceptStreamParams = TypedDict('PlaystationConceptStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationConceptReviewsDefaultParams = TypedDict('PlaystationConceptReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['latest', 'oldest', 'helpful']],
    'rating': NotRequired[int],
}, total=False)

PlaystationConceptReviewsTextResponseParams = TypedDict('PlaystationConceptReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['latest', 'oldest', 'helpful']],
    'rating': NotRequired[int],
}, total=False)

PlaystationConceptReviewsStreamParams = TypedDict('PlaystationConceptReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[Literal['latest', 'oldest', 'helpful']],
    'rating': NotRequired[int],
}, total=False)

PlaystationDealsDefaultParams = TypedDict('PlaystationDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationDealsTextResponseParams = TypedDict('PlaystationDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationDealsStreamParams = TypedDict('PlaystationDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationLatestDefaultParams = TypedDict('PlaystationLatestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationLatestTextResponseParams = TypedDict('PlaystationLatestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationLatestStreamParams = TypedDict('PlaystationLatestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationPageDefaultParams = TypedDict('PlaystationPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'alias': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationPageTextResponseParams = TypedDict('PlaystationPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'alias': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationPageStreamParams = TypedDict('PlaystationPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'alias': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationProductDefaultParams = TypedDict('PlaystationProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationProductTextResponseParams = TypedDict('PlaystationProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationProductStreamParams = TypedDict('PlaystationProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSearchDefaultParams = TypedDict('PlaystationSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSearchTextResponseParams = TypedDict('PlaystationSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSearchStreamParams = TypedDict('PlaystationSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSuggestDefaultParams = TypedDict('PlaystationSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'limit': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSuggestTextResponseParams = TypedDict('PlaystationSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'limit': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)

PlaystationSuggestStreamParams = TypedDict('PlaystationSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'limit': NotRequired[int],
    'cc': NotRequired[str],
    'l': NotRequired[str],
}, total=False)
