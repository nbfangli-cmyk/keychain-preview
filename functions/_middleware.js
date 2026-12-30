export async function onRequest(context) {
  const url = new URL(context.request.url);

  const legacyPagesHost =
    url.hostname === 'keychain-preview.pages.dev' ||
    url.hostname.endsWith('.keychain-preview.pages.dev');

  if (url.hostname === 'www.markedkeychains.com' || legacyPagesHost) {
    url.hostname = 'markedkeychains.com';
    return Response.redirect(url.toString(), 301);
  }

  return context.next();
}
