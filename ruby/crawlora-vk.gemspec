require_relative "lib/crawlora/vk/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-vk"
  spec.version = Crawlora::Vk::VERSION
  spec.summary = "VK API client for Crawlora (47 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted VK API. Access public groups, profiles, clips, photos, music, podcasts, and marketplace data. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=vk-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-vk", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-vk/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
