# AlgoSet override of Judge0 1.13.1's db/seeds.rb (mounted read-only by
# docker-compose.judge0.yml). Judge0 reseeds its languages on every start, so
# patching the database would not stick.
#
# With JUDGE0_PER_PROCESS_LIMITS=true memory is capped as address space per
# process. The JVM and V8 reserve far more address space than they use, so with
# default flags Java and Node.js cannot even start. These flags cap their heap
# and code cache so they fit in 512 MB of address space; the AlgoSet backend
# gives Java and JavaScript submissions that 512 MB (judge/judge0.py).
# Judge0 also sets a 64 MB stack limit, and every Node.js thread reserves that much,
# so Node runs with an 8 MB stack limit (deep recursion still works; tested).
# All of these were measured inside the real sandbox (512 MB, 32 processes).
require_relative 'languages/archived'
require_relative 'languages/active'

JAVA = "/usr/local/openjdk13/bin"
JVM_FLAGS = "-Xmx128m -Xss8m -XX:ReservedCodeCacheSize=32m -XX:CompressedClassSpaceSize=32m " \
            "-XX:MaxMetaspaceSize=96m -XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:CICompilerCount=1 -Xshare:off"
JAVAC_FLAGS = "-J-Xmx128m -J-XX:ReservedCodeCacheSize=32m -J-XX:CompressedClassSpaceSize=32m " \
              "-J-XX:+UseSerialGC -J-XX:TieredStopAtLevel=1 -J-Xshare:off"

OVERRIDES = {
  62 => { # Java (OpenJDK 13.0.1)
    compile_cmd: "MALLOC_ARENA_MAX=2 #{JAVA}/javac #{JAVAC_FLAGS} %s Main.java",
    run_cmd: "MALLOC_ARENA_MAX=2 #{JAVA}/java #{JVM_FLAGS} Main",
  },
  63 => { # JavaScript (Node.js 12.14.0)
    run_cmd: "ulimit -s 8192; MALLOC_ARENA_MAX=2 /usr/local/node-12.14.0/bin/node --max-old-space-size=192 script.js",
  },
}

ActiveRecord::Base.transaction do
  Language.unscoped.delete_all
  @languages.each do |language|
    language = language.merge(OVERRIDES.fetch(language[:id], {}))
    Language.create(
      id: language[:id],
      name: language[:name],
      is_archived: language[:is_archived],
      source_file: language[:source_file],
      compile_cmd: language[:compile_cmd],
      run_cmd: language[:run_cmd],
    )
  end
end
