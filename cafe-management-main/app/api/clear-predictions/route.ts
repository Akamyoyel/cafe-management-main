export async function POST(req: Request) {
  try {
    ;(global as any).cachedPredictions = null
    return new Response(JSON.stringify({ message: 'cachedPredictions cleared' }), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    })
  } catch (e) {
    return new Response(JSON.stringify({ error: String(e) }), {
      status: 500,
      headers: { 'Content-Type': 'application/json' },
    })
  }
}
