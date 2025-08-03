'use client';
import { usePathname } from 'next/navigation';
import { useState } from 'react';

export default function Page() {
  const pathname = usePathname();
  const videoUrl = decodeURIComponent(pathname.split('/').pop() as string);
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(false);

  const generateSummary = async () => {
    setLoading(true);
    try {
      const response = await fetch('https://fastapi-sawj.onrender.com/generate_summary', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          video_url: videoUrl,
          prompt: "Summarize the provided video"
        }),
      });

      if (!response.ok) {
        throw new Error(`Error: ${response.statusText}`);
      }

      const data = await response.json();
      setSummary(data.summary);
    } catch (error) {
      console.error('Failed to fetch summary:', error);
      setSummary('An error occurred while fetching the summary.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col justify-center items-center h-screen bg-gray-900 text-white px-4">
      <div className="w-full max-w-lg p-6 bg-gray-800 rounded-lg shadow-lg">
        <video
          src={videoUrl}
          controls
          className="w-full rounded-md shadow-md mb-6 border border-gray-700"
        ></video>
        <h1 className="text-2xl font-bold mb-4 text-center">Video Summary</h1>
        <button
          onClick={generateSummary}
          disabled={loading}
          className={`w-full py-2 px-4 rounded-md text-white font-semibold ${
            loading
              ? 'bg-blue-400 cursor-not-allowed'
              : 'bg-blue-600 hover:bg-blue-700 transition'
          }`}
        >
          {loading ? 'Generating...' : 'Generate Summary'}
        </button>
        <div className="mt-6 p-4 bg-gray-700 rounded-md shadow-sm">
          <h2 className="text-lg font-semibold mb-2">Summary:</h2>
          <p className="text-gray-300">{summary || 'No summary available yet.'}</p>
        </div>
      </div>
    </div>
  );
}
