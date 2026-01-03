import Head from 'next/head'

export default function GMP() {
  return (
    <div className="min-h-screen bg-background text-white">
      <Head>
        <title>Live GMP - IPO Intelligence</title>
      </Head>
      <main className="p-8">
        <h1 className="text-3xl font-bold mb-4">Live GMP</h1>
        {/* GMP chart and table will go here */}
      </main>
    </div>
  )
}
