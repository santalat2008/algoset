import { redirect } from "next/navigation";

// "Natijalarim" and the profile showed the same things; they are one page now.
export default function ProgressRedirect() {
  redirect("/profile");
}
