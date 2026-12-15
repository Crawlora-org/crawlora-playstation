require_relative "lib/crawlora/playstation/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-playstation"
  spec.version = Crawlora::Playstation::VERSION
  spec.summary = "PlayStation API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PlayStation API. Access PlayStation Store search, categories, latest releases, deals, products, and concept reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=playstation-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-playstation", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-playstation/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
