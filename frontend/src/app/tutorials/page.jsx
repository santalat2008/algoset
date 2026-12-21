import { redirect } from "next/navigation";

// The old tutorials section was replaced by the learning tracks (content/uz).
export default function TutorialsRedirect() {
  redirect("/learn");
}
