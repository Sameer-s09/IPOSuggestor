import Head from 'next/head'
import { useRouter } from 'next/router'

export default function IPODetail() {
  const router = useRouter()
  const { id } = router.query
  return (
    <div className="min-h-screen bg-background text-white">
      <Head>
        <title>IPO Detail - IPO Intelligence</title>
      </Head>
      <main className="p-8">
        <h1 className="text-3xl font-bold mb-4">IPO Detail: {id}</h1>
        {/* IPO detail, GMP chart, subscriptions, model probabilities, etc. */}
      </main>
    </div>
  )
}
