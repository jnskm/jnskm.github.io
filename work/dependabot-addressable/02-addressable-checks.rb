# Runs one advisory example input against the addressable version that Bundler loads.
# Usage: BUNDLE_GEMFILE=<Gemfile> ruby -S bundle exec ruby 02-addressable-checks.rb <check> [n]
# (n applies to alert7 only: number of letters in the input, default 22)
# Checks: alert6 alert9 alert10 alert11 alert7 alert8
# Inputs are taken from the advisory texts (GHSA-8gmh-2hhj-2hv9, -qq38-m9mg-xjj5,
# -9crm-g4mf-wc5j, -539f-xcgw-2gjg, -j82w-28jv-3pmj, -9f42-57jx-vpp3).
require "addressable/uri"
require "addressable/template"
require "benchmark"

check = ARGV.fetch(0)
v = Addressable::VERSION::STRING
t0 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
result =
  case check
  when "alert6" # normalize_path resolves ../ segments wrongly; RFC 3986 result is /secret
    Addressable::URI.normalize_path("/../../public/x/../../secret").inspect
  when "alert9" # quadratic normalize_path; n = 4000 gives a 20 KB path
    n = 4000
    Addressable::URI.normalize_path("/" + "a/" * n + "../" * n).inspect
  when "alert10" # invalid A-label decoded for display
    Addressable::URI.parse("https://xn--google-.example.org/").display_uri.host.inspect
  when "alert11" # bidi control decoded for display
    h = Addressable::URI.parse("http://xn--abcmoc-dm0c.com/").display_uri.host
    "#{h.inspect} contains_bidi_or_invisible=#{h.match?(/[\p{Cc}\p{Cf}]/)}"
  when "alert7" # exploded path expression, input starts with the operator character.
    # 2.9.0 generates (?:\/?(?:unreserved)*?)* so a run of letters has 2^n splits.
    n = Integer(ARGV.fetch(1, "22"))
    Addressable::Template.new("http://example.com{/segments*}")
      .match("http://example.com/" + "a" * n + "!").inspect
  when "alert8" # multi-variable path expression
    Addressable::Template.new("http://example.com/repos{/owner,repo,ref}")
      .match("http://example.com/repos/" + "a" * 2000 + "!").inspect
  else
    abort "unknown check #{check}"
  end
dt = Process.clock_gettime(Process::CLOCK_MONOTONIC) - t0
puts format("%-8s addressable %-6s %8.3fs  %s", check, v, dt, result[0, 120])
