"use client";

import { useEffect, useState, useRef, useMemo } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  useMap,
  useMapEvents,
} from "react-leaflet";
import L from "leaflet";
import {
  MapPin,
  Crosshair,
  Search,
  ExternalLink,
  Check,
  Loader2,
  Copy,
} from "lucide-react";

interface LocationPickerInnerProps {
  value?: { lat: number; lng: number } | null;
  onChange: (coords: { lat: number; lng: number }) => void;
  onAddressSelect?: (address: string) => void;
  defaultCenter?: [number, number];
}

const pinIcon = L.divIcon({
  html: `
    <div style="position: relative; display: flex; align-items: center; justify-content: center;">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="38" height="38" fill="#0D9488" stroke="#ffffff" stroke-width="2" style="filter: drop-shadow(0 4px 6px rgba(0,0,0,0.3));">
        <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path>
        <circle cx="12" cy="10" r="3" fill="#ffffff"></circle>
      </svg>
    </div>
  `,
  className: "civic-picker-pin",
  iconSize: [38, 38],
  iconAnchor: [19, 38],
});

// Helper component to handle map clicks
function MapEvents({
  onPick,
}: {
  onPick: (coords: { lat: number; lng: number }) => void;
}) {
  useMapEvents({
    click(e) {
      onPick({ lat: e.latlng.lat, lng: e.latlng.lng });
    },
  });
  return null;
}

// Helper component to programmatically pan/zoom map
function MapFlyTo({ center }: { center: [number, number] | null }) {
  const map = useMap();
  useEffect(() => {
    if (center && !isNaN(center[0]) && !isNaN(center[1])) {
      map.flyTo(center, Math.max(map.getZoom(), 15), {
        animate: true,
        duration: 0.8,
      });
    }
  }, [center, map]);
  return null;
}

export default function LocationPickerInner({
  value,
  onChange,
  onAddressSelect,
  defaultCenter = [12.9716, 77.5946], // Default Bengaluru Civic HQ
}: LocationPickerInnerProps) {
  const [position, setPosition] = useState<[number, number] | null>(
    value ? [value.lat, value.lng] : null
  );
  const [latInput, setLatInput] = useState<string>(
    value ? value.lat.toFixed(6) : ""
  );
  const [lngInput, setLngInput] = useState<string>(
    value ? value.lng.toFixed(6) : ""
  );
  const [searchQuery, setSearchQuery] = useState("");
  const [isSearching, setIsSearching] = useState(false);
  const [isLocating, setIsLocating] = useState(false);
  const [geocodedAddress, setGeocodedAddress] = useState<string | null>(null);
  const [isGeocoding, setIsGeocoding] = useState(false);
  const [copied, setCopied] = useState(false);
  const [flyTarget, setFlyTarget] = useState<[number, number] | null>(
    value ? [value.lat, value.lng] : null
  );

  // Sync state if value prop changes externally
  useEffect(() => {
    if (value && (!position || position[0] !== value.lat || position[1] !== value.lng)) {
      setPosition([value.lat, value.lng]);
      setLatInput(value.lat.toFixed(6));
      setLngInput(value.lng.toFixed(6));
    }
  }, [value]);

  // Reverse geocode when position updates
  const reverseGeocode = async (lat: number, lng: number) => {
    setIsGeocoding(true);
    try {
      const res = await fetch(
        `https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat=${lat}&lon=${lng}`
      );
      if (res.ok) {
        const data = await res.json();
        if (data && data.display_name) {
          setGeocodedAddress(data.display_name);
          if (onAddressSelect) {
            onAddressSelect(data.display_name);
          }
        }
      }
    } catch (e) {
      console.warn("Reverse geocode failed:", e);
    } finally {
      setIsGeocoding(false);
    }
  };

  const handlePick = (coords: { lat: number; lng: number }) => {
    const lat = Number(coords.lat.toFixed(6));
    const lng = Number(coords.lng.toFixed(6));
    setPosition([lat, lng]);
    setLatInput(lat.toFixed(6));
    setLngInput(lng.toFixed(6));
    setFlyTarget([lat, lng]);
    onChange({ lat, lng });
    reverseGeocode(lat, lng);
  };

  const handleApplyCoordinates = () => {
    const parsedLat = parseFloat(latInput);
    const parsedLng = parseFloat(lngInput);
    if (!isNaN(parsedLat) && !isNaN(parsedLng)) {
      if (parsedLat >= -90 && parsedLat <= 90 && parsedLng >= -180 && parsedLng <= 180) {
        handlePick({ lat: parsedLat, lng: parsedLng });
      }
    }
  };

  const handleCurrentLocation = () => {
    if (!navigator.geolocation) {
      alert("Geolocation is not supported by your browser");
      return;
    }
    setIsLocating(true);
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        setIsLocating(false);
        const lat = Number(pos.coords.latitude.toFixed(6));
        const lng = Number(pos.coords.longitude.toFixed(6));
        handlePick({ lat, lng });
      },
      (err) => {
        setIsLocating(false);
        alert(`Location access denied or unavailable: ${err.message}`);
      },
      { enableHighAccuracy: true, timeout: 10000, maximumAge: 0 }
    );
  };

  const handleSearchLocation = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!searchQuery.trim()) return;

    setIsSearching(true);
    try {
      const res = await fetch(
        `https://nominatim.openstreetmap.org/search?format=jsonv2&q=${encodeURIComponent(
          searchQuery
        )}&limit=1`
      );
      if (res.ok) {
        const results = await res.json();
        if (results && results.length > 0) {
          const lat = parseFloat(results[0].lat);
          const lng = parseFloat(results[0].lon);
          handlePick({ lat, lng });
          setGeocodedAddress(results[0].display_name);
        } else {
          alert("Location not found. Please try a different query or pin manually.");
        }
      }
    } catch (err) {
      console.warn("Search failed:", err);
    } finally {
      setIsSearching(false);
    }
  };

  const handleCopyCoords = () => {
    if (position) {
      navigator.clipboard.writeText(`${position[0].toFixed(6)}, ${position[1].toFixed(6)}`);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const markerEventHandlers = useMemo(
    () => ({
      dragend(e: any) {
        const marker = e.target;
        if (marker) {
          const latLng = marker.getLatLng();
          handlePick({ lat: latLng.lat, lng: latLng.lng });
        }
      },
    }),
    []
  );

  const initialCenter = position || defaultCenter;

  return (
    <div className="space-y-3">
      {/* Search and GPS Bar */}
      <div className="flex flex-col sm:flex-row gap-2">
        <form
          onSubmit={handleSearchLocation}
          className="relative flex-1 flex items-center"
        >
          <Search className="absolute left-3 h-4 w-4 text-slate-400" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search landmark, colony, or address..."
            className="w-full pl-9 pr-20 py-2 text-xs rounded-lg border border-slate-200 bg-white focus:outline-none focus:ring-2 focus:ring-teal-500/20 focus:border-teal-600 transition"
          />
          <button
            type="submit"
            disabled={isSearching || !searchQuery.trim()}
            className="absolute right-1 px-2.5 py-1 text-xs font-semibold rounded-md bg-teal-600 text-white hover:bg-teal-700 disabled:opacity-50 transition flex items-center gap-1"
          >
            {isSearching ? <Loader2 className="h-3 w-3 animate-spin" /> : "Search"}
          </button>
        </form>

        <button
          type="button"
          onClick={handleCurrentLocation}
          disabled={isLocating}
          className="inline-flex items-center justify-center gap-1.5 px-3 py-2 text-xs font-semibold rounded-lg border border-teal-200 bg-teal-50/70 text-teal-800 hover:bg-teal-100 disabled:opacity-50 transition"
        >
          {isLocating ? (
            <Loader2 className="h-3.5 w-3.5 animate-spin text-teal-700" />
          ) : (
            <Crosshair className="h-3.5 w-3.5 text-teal-700" />
          )}
          <span>Detect GPS</span>
        </button>
      </div>

      {/* Interactive Map Container */}
      <div className="relative h-72 w-full rounded-xl border border-slate-200 overflow-hidden shadow-sm bg-slate-100">
        <MapContainer
          center={initialCenter}
          zoom={14}
          scrollWheelZoom={true}
          className="h-full w-full z-0"
        >
          <TileLayer
            attribution='&copy; <a href="https://openfreemap.org" target="_blank" rel="noopener">OpenFreeMap</a> &amp; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />
          <MapEvents onPick={handlePick} />
          <MapFlyTo center={flyTarget} />
          {position && (
            <Marker
              position={position}
              icon={pinIcon}
              draggable={true}
              eventHandlers={markerEventHandlers}
            />
          )}
        </MapContainer>

        {/* Floating Instruction overlay */}
        <div className="absolute top-2 left-2 z-[400] max-w-[280px] rounded-lg bg-white/95 px-2.5 py-1.5 text-[11px] font-medium text-slate-700 shadow-md backdrop-blur border border-slate-100">
          {position ? (
            <div className="flex items-center gap-1.5 text-teal-800 font-semibold">
              <MapPin className="h-3.5 w-3.5 text-teal-600 shrink-0" />
              <span>Pin dropped (drag pin or click map to move)</span>
            </div>
          ) : (
            <div className="flex items-center gap-1.5 text-slate-600">
              <MapPin className="h-3.5 w-3.5 text-amber-500 shrink-0" />
              <span>Click anywhere on the map to pin exact coordinates</span>
            </div>
          )}
        </div>

        {/* OpenFreeMap source badge */}
        <div className="absolute bottom-2 right-2 z-[400] rounded bg-white/90 px-2 py-0.5 text-[10px] text-slate-500 font-medium shadow-sm backdrop-blur border border-slate-200/80">
          Powered by <a href="https://openfreemap.org" target="_blank" rel="noopener noreferrer" className="text-teal-700 font-semibold hover:underline">OpenFreeMap</a>
        </div>
      </div>

      {/* Exact Coordinates Inputs & Verification */}
      <div className="rounded-xl border border-slate-200 bg-slate-50/80 p-3 space-y-2.5">
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2">
          <span className="text-xs font-semibold text-slate-800 flex items-center gap-1.5">
            <MapPin className="h-3.5 w-3.5 text-teal-600" />
            Exact Geographic Coordinates (WGS-84)
          </span>

          {position && (
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={handleCopyCoords}
                className="inline-flex items-center gap-1 px-2 py-1 text-[11px] font-medium rounded-md bg-white border border-slate-200 text-slate-700 hover:bg-slate-100 transition"
              >
                {copied ? <Check className="h-3 w-3 text-emerald-600" /> : <Copy className="h-3 w-3 text-slate-500" />}
                {copied ? "Copied" : "Copy Lat, Lng"}
              </button>

              <a
                href={`https://www.openstreetmap.org/?mlat=${position[0]}&mlon=${position[1]}#map=17/${position[0]}/${position[1]}`}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 px-2 py-1 text-[11px] font-medium rounded-md bg-teal-50 border border-teal-200 text-teal-700 hover:bg-teal-100 transition"
              >
                <span>Verify on Map</span>
                <ExternalLink className="h-3 w-3" />
              </a>
            </div>
          )}
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          <div>
            <label className="text-[11px] font-medium text-slate-600 block mb-1">
              Latitude (e.g. 12.971598)
            </label>
            <input
              type="number"
              step="any"
              value={latInput}
              onChange={(e) => setLatInput(e.target.value)}
              onBlur={handleApplyCoordinates}
              placeholder="12.971598"
              className="w-full px-2.5 py-1.5 text-xs font-mono rounded-md border border-slate-200 bg-white focus:outline-none focus:ring-1 focus:ring-teal-600"
            />
          </div>
          <div>
            <label className="text-[11px] font-medium text-slate-600 block mb-1">
              Longitude (e.g. 77.594563)
            </label>
            <input
              type="number"
              step="any"
              value={lngInput}
              onChange={(e) => setLngInput(e.target.value)}
              onBlur={handleApplyCoordinates}
              placeholder="77.594563"
              className="w-full px-2.5 py-1.5 text-xs font-mono rounded-md border border-slate-200 bg-white focus:outline-none focus:ring-1 focus:ring-teal-600"
            />
          </div>
        </div>

        {/* Resolved Address feedback */}
        {(geocodedAddress || isGeocoding) && (
          <div className="pt-1 border-t border-slate-200/70 text-[11px] text-slate-600 flex items-start gap-1.5">
            {isGeocoding ? (
              <>
                <Loader2 className="h-3.5 w-3.5 animate-spin text-teal-600 shrink-0 mt-0.5" />
                <span>Resolving landmark &amp; address...</span>
              </>
            ) : (
              <>
                <span className="font-semibold text-slate-700 shrink-0">Resolved Area:</span>
                <span className="line-clamp-2 text-slate-600">{geocodedAddress}</span>
              </>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
