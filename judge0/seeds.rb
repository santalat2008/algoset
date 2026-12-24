require_relative 'languages/archived'
require_relative 'languages/active'

JAVA = "/usr/local/openjdk13/bin"
JVM_FLAGS = "-Xmx128m -Xss8m -XX:ReservedCodeCacheSize=32m -XX:CompressedClassSpaceSize=32m " \
            "-XX:MaxMetaspaceSize=96m -XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:CICompilerCount=1 -Xshare:off"
JAVAC_FLAGS = "-J-Xmx128m -J-XX:ReservedCodeCacheSize=32m -J-XX:CompressedClassSpaceSize=32m " \
              "-J-XX:+UseSerialGC -J-XX:TieredStopAtLevel=1 -J-Xshare:off"

OVERRIDES = {
  62 => {
    compile_cmd: "MALLOC_ARENA_MAX=2 #{JAVA}/javac #{JAVAC_FLAGS} %s Main.java",
    run_cmd: "MALLOC_ARENA_MAX=2 #{JAVA}/java #{JVM_FLAGS} Main",
  },
  63 => {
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
