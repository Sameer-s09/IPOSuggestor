import Head from 'next/head'

export default function Insights() {
  return (
    <div className="min-h-screen bg-background text-white">
      <Head>
        <title>Insights - IPO Intelligence</title>
      </Head>
      <main className="p-8">
        <h1 className="text-3xl font-bold mb-4">Insights</h1>
        {/* Feature importance, recent patterns, etc. */}
      </main>
    </div>
  )
}
