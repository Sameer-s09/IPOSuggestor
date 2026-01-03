import Head from 'next/head'

export default function Explorer() {
  return (
    <div className="min-h-screen bg-background text-white">
      <Head>
        <title>Historical IPO Explorer</title>
      </Head>
      <main className="p-8">
        <h1 className="text-3xl font-bold mb-4">Historical IPO Explorer</h1>
        {/* Filters, charts, and tables for historical IPOs */}
      </main>
    </div>
  )
}
