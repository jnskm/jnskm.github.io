# Contract 13c test, mocked HTTP, temporary copy. Usage: ruby test_compress_ruby.rb [dir with the two scripts]
require 'net/http'; require 'json'; require 'fileutils'; require 'tmpdir'; require 'rbconfig'
if ENV['MOCK_LOG'] # loaded with -r into the script processes: no network is used
  Net::HTTP.prepend(Module.new do
    def request(req)
      File.write(ENV['MOCK_LOG'], "#{req.method} #{req.path} #{req.body if req.path != '/shrink'}\n", mode: 'a')
      reply = Struct.new(:code, :body)
      File.write(ENV['RESAVE'], 'NEWER') if ENV['RESAVE'] && !File.exist?(ENV['RESAVE'] + '.once') && File.write(ENV['RESAVE'] + '.once', '')
      return reply.new('201', { output: { url: 'https://api.tinify.com/output/x' } }.to_json) if req.path == '/shrink'
      return reply.new(ENV.fetch('RESIZE_CODE', '200'), 'RESIZED') if req.method == 'POST'
      reply.new('200', ENV['EMPTY'] ? '' : 'SMALL')
    end
  end)
end
return unless __FILE__ == $0
src = File.expand_path(ARGV[0] || File.join(__dir__, '..', '..', 'scripts'))
$failed = false
def check(name, ok) = (puts("#{ok ? 'PASS' : 'FAIL'} #{name}"); $failed ||= !ok)
Dir.mktmpdir do |t|
  books = File.join(t, 'assets/images/books'); log = File.join(t, 'log')
  FileUtils.mkdir_p([books, "#{t}/scripts", "#{t}/assets/images/music"])
  %w[compress_images.rb watch_images.rb].each { |f| FileUtils.cp("#{src}/#{f}", "#{t}/scripts") }
  env = { 'MOCK_LOG' => log, 'TINYPNG_API_KEY' => 'fake', 'RUBYOPT' => "-r#{File.expand_path(__FILE__)}" }
  run = ->(img, code = '200') { system(env.merge('RESIZE_CODE' => code), RbConfig.ruby, "#{t}/scripts/compress_images.rb", img, out: File::NULL) }
  img = "#{books}/a.jpg"
  File.write(img, 'ORIG1'); File.write(log, ''); run.(img)
  check('resize reply body is written', File.read(img) == 'RESIZED')
  check('no second download after resize', !File.read(log).include?('GET'))
  m = "#{t}/assets/images/music/a.png"; File.write(m, 'M'); run.(m)
  sizes = File.read(log).scan(/"width":(\d+),"height":(\d+)/)
  check("book and music sizes: #{sizes}", sizes == [%w[1000 1500], %w[1000 1000]])
  File.write(img, 'ORIG2'); run.(img, '500')
  check('failed resize keeps compressed image', File.read(img) == 'SMALL')
  File.write(img, 'ORIG3'); run.(img, '500'); File.write(img, 'ORIG1'); run.(img, '500')
  saved = Dir["#{img}*.backup"].map { |f| File.read(f) }.sort
  check("each original kept once: #{saved}", saved == %w[ORIG1 ORIG2 ORIG3])
  File.write(img, 'ORIG4'); File.chmod(0o640, img); before = File.stat(img); run.(img)
  check('mode and mtime are kept', [File.stat(img).mode, File.stat(img).mtime] == [before.mode, before.mtime])
  File.write(img, 'ORIG5'); env['EMPTY'] = '1'
  check('empty reply: image kept, exit status 1', run.(img, '500') == false && File.read(img) == 'ORIG5'); env.delete('EMPTY')
  b = "#{books}/b.jpg"; env['RESAVE'] = b
  File.write(b, 'FIRST'); run.(b)
  check('save during compression is kept', File.read(b) == 'NEWER')
  File.delete(b) # .once stays, so the a.jpg phase below has no simulated second save
  File.delete(img); File.write(log, ''); File.symlink('missing', "#{books}/broken.jpg")
  pid = spawn(env.merge('RESIZE_CODE' => '500'), RbConfig.ruby, "#{t}/scripts/watch_images.rb", out: File::NULL)
  begin
    sleep 1; File.delete("#{books}/broken.jpg") # the watcher must have started despite the broken link
    [1, 2].each do |n|
      sleep 1; File.write(img, "SAVE#{n}"); sleep 8
      count = File.read(log).scan('/shrink').size
      check("watcher: #{n} save(s), #{count} compression(s)", count == n)
    end
    File.delete("#{b}.once"); File.write(b, 'FIRST'); sleep 8
    check('watcher compresses a save made during compression', File.read(b) == 'SMALL' && Dir["#{b}*.backup"].any? { |f| File.read(f) == 'NEWER' })
    many = (1..3).map { |n| "#{books}/m#{n}.jpg" }
    many.each { |f| File.write(f, 'MANY'); File.utime(Time.now - 60, Time.now - 60, f) }; sleep 6
    check('watcher compresses new files with an older mtime', many.all? { |f| File.read(f) == 'SMALL' })
  ensure
    Process.kill('TERM', pid); Process.wait(pid)
  end
end
exit($failed ? 1 : 0)
