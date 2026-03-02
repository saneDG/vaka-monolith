import React, { useEffect, useState } from 'react';
import { Users, AlertTriangle, Clock } from 'lucide-react';

interface RyhmanTilanne {
  ryhma: string;
  lapsi_maara: number;
  henkilosto_maara: number;
  suhde: number;
  raja_ylittynyt: boolean;
  alle_3v_maara: number;
  yli_3v_maara: number;
}

const DashboardPage: React.FC = () => {
  const [tilanteet, setTilanteet] = useState<RyhmanTilanne[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Mock data for now - will be replaced with API call
    const mockData: RyhmanTilanne[] = [
      {
        ryhma: "Aurinko",
        lapsi_maara: 15,
        henkilosto_maara: 3,
        suhde: 5.0,
        raja_ylittynyt: false,
        alle_3v_maara: 8,
        yli_3v_maara: 7
      },
      {
        ryhma: "Kuu",
        lapsi_maara: 12,
        henkilosto_maara: 2,
        suhde: 6.0,
        raja_ylittynyt: false,
        alle_3v_maara: 5,
        yli_3v_maara: 7
      },
      {
        ryhma: "Tähti",
        lapsi_maara: 18,
        henkilosto_maara: 2,
        suhde: 9.0,
        raja_ylittynyt: true,
        alle_3v_maara: 3,
        yli_3v_maara: 15
      }
    ];
    
    setTimeout(() => {
      setTilanteet(mockData);
      setLoading(false);
    }, 1000);
  }, []);

  const totalChildren = tilanteet.reduce((sum, t) => sum + t.lapsi_maara, 0);
  const totalStaff = tilanteet.reduce((sum, t) => sum + t.henkilosto_maara, 0);
  const alertGroups = tilanteet.filter(t => t.raja_ylittynyt);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="p-6 max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">VAKA Dashboard</h1>
        <p className="text-gray-600">Reaaliaikainen tilannekatsaus</p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="card">
          <div className="flex items-center">
            <div className="p-3 rounded-full bg-blue-100 mr-4">
              <Users className="h-6 w-6 text-blue-600" />
            </div>
            <div>
              <p className="text-sm font-medium text-gray-600">Paikalla olevia lapsia</p>
              <p className="text-2xl font-bold text-gray-900">{totalChildren}</p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className="p-3 rounded-full bg-green-100 mr-4">
              <Users className="h-6 w-6 text-green-600" />
            </div>
            <div>
              <p className="text-sm font-medium text-gray-600">Henkilöstöä paikalla</p>
              <p className="text-2xl font-bold text-gray-900">{totalStaff}</p>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="flex items-center">
            <div className={`p-3 rounded-full mr-4 ${alertGroups.length > 0 ? 'bg-red-100' : 'bg-green-100'}`}>
              <AlertTriangle className={`h-6 w-6 ${alertGroups.length > 0 ? 'text-red-600' : 'text-green-600'}`} />
            </div>
            <div>
              <p className="text-sm font-medium text-gray-600">Hälytyksiä</p>
              <p className="text-2xl font-bold text-gray-900">{alertGroups.length}</p>
            </div>
          </div>
        </div>
      </div>

      {/* Alerts */}
      {alertGroups.length > 0 && (
        <div className="mb-8">
          <div className="alert-danger">
            <div className="flex items-center">
              <AlertTriangle className="h-5 w-5 mr-2" />
              <strong>Henkilöstösuhde ylittynyt!</strong>
            </div>
            <p className="mt-2">
              Seuraavissa ryhmissä henkilöstösuhde ylittää lailliset rajat: {alertGroups.map(g => g.ryhma).join(', ')}
            </p>
          </div>
        </div>
      )}

      {/* Group Status */}
      <div className="card">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Ryhmien tilanne</h2>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Ryhmä
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Lapsia paikalla
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Henkilöstöä
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Suhde
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Alle 3v / Yli 3v
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Tila
                </th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {tilanteet.map((tilanne) => (
                <tr key={tilanne.ryhma} className={tilanne.raja_ylittynyt ? 'bg-red-50' : ''}>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                    {tilanne.ryhma}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {tilanne.lapsi_maara}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {tilanne.henkilosto_maara}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {tilanne.suhde.toFixed(1)}:1
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                    {tilanne.alle_3v_maara} / {tilanne.yli_3v_maara}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    {tilanne.raja_ylittynyt ? (
                      <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800">
                        <AlertTriangle className="w-3 h-3 mr-1" />
                        Ylittynyt
                      </span>
                    ) : (
                      <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                        OK
                      </span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Last Updated */}
      <div className="mt-6 flex items-center text-sm text-gray-500">
        <Clock className="h-4 w-4 mr-1" />
        Päivitetty: {new Date().toLocaleString('fi-FI')}
      </div>
    </div>
  );
};

export default DashboardPage;