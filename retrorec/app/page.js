'use client';

import { useState } from 'react';

async function getMovieRecommendation(searchString) {
  const response = await fetch('http://localhost:5050/recommend', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ request: searchString }),
  });
  
  if (!response.ok) {
    throw new Error('Failed to fetch movie recommendation');
  }
  
  return await response.json();
}

export default function Home() {
  const [mood, setMood] = useState('');
  const [loading, setLoading] = useState(false);
  const [movie, setMovie] = useState(null);
  const [showSearch, setShowSearch] = useState(true);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!mood.trim()) return;
    
    setLoading(true);
    try {
      const recommendation = await getMovieRecommendation(mood);
      setMovie(recommendation);
      setShowSearch(false);
    } catch (error) {
      console.error('Error fetching recommendation:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleNewMovie = () => {
    setShowSearch(true);
    setMovie(null);
    setMood('');
  };

  return (
    <div className="min-h-screen bg-black scanlines diagonal-lines flex items-center justify-center p-4">
      <div className="w-full max-w-4xl relative z-10">
        {showSearch ? (
          <div className="flex flex-col items-center justify-center min-h-[80vh]">
            <h1 className="text-6xl md:text-8xl font-bold mb-4 neon-cyan subtle-glitch text-center">
              RETRO REC
            </h1>
            <p className="text-2xl md:text-3xl mb-12 neon-magenta text-center italic">
              Find Your Perfect 80s Movie Vibe
            </p>
            
            <form onSubmit={handleSubmit} className="w-full max-w-2xl">
              <div className="flex flex-col md:flex-row gap-4 items-center">
                <input
                  type="text"
                  value={mood}
                  onChange={(e) => setMood(e.target.value)}
                  placeholder="What's your mood? (e.g., nostalgic, action-packed, romantic...)"
                  className="retro-input flex-1 w-full px-6 py-4 text-xl rounded-none"
                  disabled={loading}
                />
                <button
                  type="submit"
                  disabled={loading || !mood.trim()}
                  className="retro-button px-8 py-4 text-xl font-bold uppercase tracking-wider rounded-none whitespace-nowrap"
                >
                  {loading ? 'LOADING...' : 'GO'}
                </button>
              </div>
            </form>
          </div>
        ) : (
          <div className="flex flex-col items-center animate-fadeIn">
            <div className="mb-6">
              <button
                onClick={handleNewMovie}
                className="retro-button px-6 py-3 text-lg font-bold uppercase tracking-wider rounded-none mb-8"
              >
                Find a New Movie
              </button>
            </div>
            
            {movie && (
              <div className="retro-terminal">
                <div className="terminal-header">
                  <div className="terminal-dots">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                  <div className="terminal-title">RETRO MOVIE DATABASE v1.0</div>
                </div>
                <div className="terminal-screen">
                  <div className="terminal-content">
                    {movie.trailer_url && (
                      <div className="mb-4 flex justify-center">
                        <div className="w-full max-w-2xl aspect-video">
                          <iframe
                            src={movie.trailer_url.replace('watch?v=', 'embed/')}
                            title={`${movie.movie.title} trailer`}
                            className="w-full h-full border-2 border-cyan-400"
                            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                            allowFullScreen
                          />
                        </div>
                      </div>
                    )}
                    
                    <div className="movie-header">
                      <h2 className="movie-title">{movie.movie.title}</h2>
                      <div className="movie-year">[{movie.movie.release_year}]</div>
                    </div>
                    
                    <div className="terminal-section">
                      <div className="section-label">&gt; IN A WORLD...</div>
                      <div className="section-content italic">{movie.vhs_trailer}</div>
                    </div>
                    
                    {movie.reason && (
                      <div className="terminal-section">
                        <div className="section-label">&gt; WHY THIS MOVIE?</div>
                        <div className="section-content">{movie.reason}</div>
                      </div>
                    )}
                    
                    {movie.short_summary && (
                      <div className="terminal-section">
                        <div className="section-label">&gt; QUICK SUMMARY</div>
                        <div className="section-content">{movie.short_summary}</div>
                      </div>
                    )}
                    
                    <div className="terminal-section">
                      <div className="section-label">&gt; SYNOPSIS</div>
                      <div className="section-content">{movie.movie.summary}</div>
                    </div>
                    
                    <div className="terminal-section">
                      <div className="section-label">&gt; STARRING</div>
                      <div className="section-content">{movie.movie.main_actors.join(' • ')}</div>
                    </div>
                    
                    {movie.movie.imdb_link && (
                      <div className="terminal-section">
                        <div className="section-label">&gt; IMDB</div>
                        <div className="section-content">
                          <a 
                            href={movie.movie.imdb_link} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="text-cyan-400 hover:text-cyan-300 underline"
                          >
                            View on IMDB
                          </a>
                        </div>
                      </div>
                    )}
                    
                    <div className="terminal-cursor">█</div>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}