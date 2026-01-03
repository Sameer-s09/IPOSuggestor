import Head from 'next/head'

export default function Home() {
  return (
    <div className="min-h-screen bg-background text-white">
      <Head>
        <title>IPO Intelligence Platform</title>
      </Head>
      <main className="p-8">
        <h1 className="text-3xl font-bold mb-4">Today’s IPOs</h1>
        {/* IPO list will go here */}
      </main>
    </div>
  )
}
