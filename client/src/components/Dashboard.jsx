import React, { useState } from 'react';
import { Search, ArrowRight, Loader, TrendingUp, TrendingDown, Minus } from 'lucide-react';
import { analyzeTicker } from '../api';
import ChartViewer from './ChartViewer';

const Dashboard = () => {
    const [ticker, setTicker] = useState('');
    const [loading, setLoading] = useState(false);
    const [data, setData] = useState(null);
    const [error, setError] = useState(null);

    const handleSearch = async (e) => {
        e.preventDefault();
        if (!ticker) return;

        setLoading(true);
        setError(null);
        setData(null);

        try {
            const result = await analyzeTicker(ticker);
            setData(result);
        } catch (err) {
            setError(err.response?.data?.error || "Failed to analyze ticker. Please check the symbol and try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="space-y-8">
            {/* Search Section */}
            <div className="flex flex-col items-center justify-center space-y-4 py-8">
                <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 text-transparent bg-clip-text">
                    Stock Market Forecaster
                </h1>
                <p className="text-gray-400">
                    Advanced AI analysis, multi-horizon predictions, and sentiment scanning.
                </p>

                <form onSubmit={handleSearch} className="w-full max-w-md relative flex items-center">
                    <Search className="absolute left-4 text-gray-500" size={20} />
                    <input
                        type="text"
                        value={ticker}
                        onChange={(e) => setTicker(e.target.value.toUpperCase())}
                        placeholder="Enter Information (e.g., AAPL, TSLA)"
                        className="w-full bg-gray-800 border border-gray-700 text-white pl-12 pr-4 py-3 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 transition-all shadow-lg"
                    />
                    <button
                        type="submit"
                        disabled={loading}
                        className="absolute right-2 bg-blue-600 hover:bg-blue-700 text-white p-2 rounded-lg transition-colors disabled:opacity-50"
                    >
                        {loading ? <Loader className="animate-spin" size={20} /> : <ArrowRight size={20} />}
                    </button>
                </form>

                {error && (
                    <div className="text-red-400 bg-red-900/20 px-4 py-2 rounded-lg border border-red-800">
                        {error}
                    </div>
                )}
            </div>

            {/* Results Section */}
            {data && (
                <div className="space-y-6 animate-fade-in">
                    {/* Metrics Grid */}
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                        <MetricCard
                            label="Current Price"
                            value={`$${data.last_price.toFixed(2)}`}
                            subtext={data.last_date}
                            icon={<TrendingUp className="text-blue-400" />}
                        />
                        <MetricCard
                            label="5-Day Forecast"
                            value={`$${data.prediction_5d.price.toFixed(2)}`}
                            subtext={`${data.prediction_5d.change_pct > 0 ? '+' : ''}${data.prediction_5d.change_pct.toFixed(2)}%`}
                            trend={data.prediction_5d.change_pct > 0 ? 'up' : 'down'}
                        />
                        <MetricCard
                            label="Sentiment"
                            value={data.sentiment.label}
                            subtext={`Score: ${data.sentiment.score.toFixed(2)}`}
                            color={data.sentiment.score > 0 ? 'text-green-400' : 'text-red-400'}
                        />
                        <MetricCard
                            label="Backtest Return"
                            value={`${data.backtest.return_pct.toFixed(1)}%`}
                            subtext={`Win Rate: ${data.backtest.return_pct > 0 ? 'High' : 'Low'}`}
                            trend={data.backtest.return_pct > 0 ? 'up' : 'down'}
                        />
                    </div>

                    {/* Charts Area */}
                    <ChartViewer files={data.files} ticker={data.ticker} />
                </div>
            )}
        </div>
    );
};

const MetricCard = ({ label, value, subtext, icon, trend, color }) => (
    <div className="bg-gray-800 rounded-xl p-6 border border-gray-700 hover:border-blue-500/50 transition-all shadow-lg">
        <div className="flex justify-between items-start mb-2">
            <span className="text-gray-400 text-sm font-medium">{label}</span>
            {icon || (trend && (
                trend === 'up' ? <TrendingUp className="text-green-400" size={20} /> : <TrendingDown className="text-red-400" size={20} />
            ))}
        </div>
        <div className={`text-2xl font-bold mb-1 ${color || 'text-white'}`}>
            {value}
        </div>
        <div className={`text-sm ${trend === 'up' ? 'text-green-400' : trend === 'down' ? 'text-red-400' : 'text-gray-500'}`}>
            {subtext}
        </div>
    </div>
);

export default Dashboard;
