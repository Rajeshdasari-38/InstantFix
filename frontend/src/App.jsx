import { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import './index.css';

// Bottom Navigation Component
const BottomNav = ({ currentPage, setCurrentPage }) => (
  <nav className="fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 p-2 z-50">
    <div className="flex justify-around w-full max-w-2xl mx-auto">
      <Link
        to="/"
        className={`flex flex-col items-center justify-center px-2 py-1 ${
          currentPage === 'home'
            ? 'text-primary font-medium'
            : 'text-gray-500 hover:text-primary hover:bg-gray-100'
        }`}
        onClick={() => setCurrentPage('home')}
      >
        <svg className="w-5 h-5 mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path className="stroke-2" strokeWidth={2} d="M3 12l2-2l6 6l6-6l2 2"/>
        </svg>
        <span className="text-xs">Home</span>
      </Link>

      <Link
        to="/history"
        className={`flex flex-col items-center justify-center px-2 py-1 ${
          currentPage === 'history'
            ? 'text-primary font-medium'
            : 'text-gray-500 hover:text-primary hover:bg-gray-100'
        }`}
        onClick={() => setCurrentPage('history')}
      >
        <svg className="w-5 h-5 mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path className="stroke-2" strokeWidth={2} d="M13 20h6v-2h-6v2zM3 8h6v-2H3v2zm5 8h3v-2h-3v2zm0 4h3v-2h-3v2zm-6-4h6v-2H3v2zM3 2a1 1 0 0 0-1 1v2a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1V3a1 1 0 0 0-1-1H2zm2 1a1 1 0 0 1 1 1h2a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1v-2zm0 2h2a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1v-2zm6-5a1 1 0 0 1 1 1h2a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-2a1 1 0 0 1-1-1v-2zm4 8a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1v-2a1 1 0 0 1 1-1h2z"/>
        </svg>
        <span>History</span>
      </Link>

      <Link
        to="/maggie"
        className={`flex flex-col items-center justify-center px-2 py-1 ${
          currentPage === 'maggie'
            ? 'text-primary font-medium'
            : 'text-gray-500 hover:text-primary hover:bg-gray-100'
        }`}
        onClick={() => setCurrentPage('maggie')}
      >
        <svg className="w-5 h-5 mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path className="stroke-2" strokeWidth={2} d="M9 19v-6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v6m2-7v6m0 0H5m2-7V5m6.36 4.36 1.414 1.414-1.06 1.06-1.414-1.414 1.06-1.06z"/>
        </svg>
        <span>Maggie</span>
      </Link>

      <Link
        to="/alerts"
        className={`flex flex-col items-center justify-center px-2 py-1 ${
          currentPage === 'alerts'
            ? 'text-primary font-medium'
            : 'text-gray-500 hover:text-primary hover:bg-gray-100'
        }`}
        onClick={() => setCurrentPage('alerts')}
      >
        <svg className="w-5 h-5 mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path className="stroke-2" strokeWidth={2} d="M12 9v2m0 4v2m0-6v2m2-6v2m-2-6v2m6-3a9 9 0 1 1-18 0 9 9 0 0 1 18 0zM12 9l-3 3m0 0l-3 3m3-3l3 3"/>
        </svg>
        <span>Alerts</span>
      </Link>

      <Link
        to="/account"
        className={`flex flex-col items-center justify-center px-2 py-1 ${
          currentPage === 'account'
            ? 'text-primary font-medium'
            : 'text-gray-500 hover:text-primary hover:bg-gray-100'
        }`}
        onClick={() => setCurrentPage('account')}
      >
        <svg className="w-5 h-5 mb-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path className="stroke-2" strokeWidth={2} d="M16 7a4 4 0 1 1-8 0 4 4 0 0 1 8 0zM12 14a7 7 0 0 0-7 7h14a7 7 0 0 0-7-7z"/>
        </svg>
        <span>Account</span>
      </Link>
    </div>
  </nav>
);

// Chat Bubble Component
const ChatBubble = ({ role, content }) => (
  <div className={`p-3 rounded-lg max-w-3/4 mb-2 ${
    role === 'technician'
      ? 'bg-primary text-white ml-auto'
      : 'bg-gray-100 text-gray-800 mr-auto'
  }`}
    aria-label={content}
  >
    {content}
  </div>
);

// Quick Reply Chip Component
const QuickReplyChip = ({ label, onClick, isSelected }) => (
  <button
    onClick={onClick}
    className={`inline-flex items-center rounded-full px-3 py-1 text-sm font-medium transition-colors ${
      isSelected
        ? 'bg-primary text-white'
        : 'bg-gray-100 text-gray-700 hover:bg-gray-200 hover:text-gray-900'
    }`}
  >
    {label}
  </button>
);

// Page Components
const HomePage = () => {
  const [booking, setBooking] = useState(null);

  useEffect(() => {
    // Check for existing booking or fetch new one
    fetch('/api/bookings/', {
      method: 'GET',
      headers: { 'Content-Type': 'application/json' }
    }).then(r => r.json()).then(data => {
      if (data.length > 0) setBooking(data[0]);
    });
  }, []);

  return (
    <div className="min-h-screen p-4 pt-20">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Welcome to InstantFix</h1>

      {booking && (
        <div className="bg-white p-4 rounded-lg shadow mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-2">Booking Confirmed</h2>
          <p className="text-gray-600 mb-3">Device: {booking.device_type}</p>
          <p className="text-gray-600 mb-3">Problem: {booking.problem}</p>
          <p className="text-gray-600">Technician: {booking.technician ? booking.technician.name : 'Pending'}</p>

          <div>
            <QuickReplyChip
              label="Approve Additional Repair"
              onClick={() => window.location.href = '/maggie'}
              isSelected={false}
            />
            <QuickReplyChip
              label="View Status"
              onClick={() => window.location.href = '/history'}
              isSelected={false}
            />
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 gap-4 max-w-2xl">
        <div className="bg-white p-6 rounded-lg shadow hover:bg-gray-50 transition">
          <h3 className="text-xl font-semibold text-gray-900 mb-2">New Booking</h3>
          <p className="text-gray-500">Create a new repair booking for a customer</p>
          <button
            onClick={() => window.location.href = '/maggie'}
            className="mt-3 inline-block text-primary hover:underline"
          >
            Start New Booking
          </button>
        </div>

        <div className="bg-white p-6 rounded-lg shadow hover:bg-gray-50 transition">
          <h3 className="text-xl font-semibold text-gray-900 mb-2">My Bookings</h3>
          <p className="text-gray-500">View all your repair bookings</p>
          <button
            onClick={() => window.location.href = '/history'}
            className="mt-3 inline-block text-primary hover:underline"
          >
            View Bookings
          </button>
        </div>
      </div>
    </div>
  );
};

const HistoryPage = () => {
  const [bookings, setBookings] = useState([]);
  const [technicianJobs, setTechnicianJobs] = useState([]);

  useEffect(() => {
    fetch('/api/history/?user_id=1&role=customer')
      .then(r => r.json()).then(setBookings);
    fetch('/api/history/?user_id=1&role=technician')
      .then(r => r.json()).then(setTechnicianJobs);
  }, []);

  return (
    <div className="min-h-screen p-4 pt-20">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Booking History</h1>

      <div className="grid grid-cols-1 gap-4 max-w-3xl">
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Customer Bookings</h2>
          {bookings.length === 0 ? (
            <p className="text-gray-500">No bookings found</p>
          ) : (
            <ul className="space-y-3">
              {bookings.map((b, i) => (
                <li key={i} className="p-3 bg-gray-50 rounded-lg">
                  <div className="font-medium">{b.device_type} - {b.problem}</div>
                  <div className="text-sm text-gray-500">Status: {b.status}</div>
                  <div className="text-xs text-gray-400">Created: {b.created_at ? b.created_at.substring(0, 10) : 'N/A'}</div>
                </li>
              ))}
            </ul>
          )}
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Technician Jobs</h2>
          {technicianJobs.length === 0 ? (
            <p className="text-gray-500">No technician jobs found</p>
          ) : (
            <ul className="space-y-3">
              {technicianJobs.map((j, i) => (
                <li key={i} className="p-3 bg-gray-50 rounded-lg">
                  <div className="font-medium">Job {j.id} - {j.booking.customer.name}</div>
                  <div className="text-sm text-gray-500">Status: {j.status}</div>
                  <div className="text-xs text-gray-400">Device: {j.booking.device_type}</div>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
};

const MaggiePage = () => {
  const [selectedRepair, setSelectedRepair] = useState(null);
  const [showInvoice, setShowInvoice] = useState(false);
  const [invoice, setInvoice] = useState(null);

  // Sequential flow steps
  const steps = [
    { id: 1, label: 'Booking Confirmation', completed: true, description: 'Repair booking confirmed' },
    { id: 2, label: 'Technician Assignment', completed: true, description: 'Technician assigned to job' },
    { id: 3, label: 'Additional Repair Approval', completed: false, description: 'Approve additional repair needed' },
    { id: 4, label: 'Payment Confirmation', completed: false, description: 'Payment processed successfully' },
    { id: 5, label: 'Invoice', completed: false, description: 'Invoice generated and sent' },
  ];

  const handleApproveAdditional = () => {
    setSelectedRepair('screen_replacement');
    setShowInvoice(false);
  };

  const handlePaymentConfirm = () => {
    setShowInvoice(true);
    setInvoice({
      id: Date.now(),
      bookingId: 1,
      customerName: 'Priya Sharma',
      total: 5200,
      items: [
        { name: 'iPhone 13 Display', price: 4500, quantity: 1 },
        { name: 'Labor', price: 700, quantity: 1 }
      ],
      createdAt: new Date().toISOString()
    });
  };

  return (
    <div className="min-h-screen p-4 pt-20">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Maggie Technician Tools</h1>

      {/* Step Progress */}
      <div className="grid grid-cols-5 gap-2 mb-6">
        {steps.map(step => (
          <div
            key={step.id}
            className={`flex flex-col items-center py-1 ${
              step.completed
                ? 'bg-primary text-white'
                : 'bg-gray-100 text-gray-500'
            } rounded`}
          >
            <span className="text-xs font-medium">{step.id}</span>
            <span className="text-xs">{step.label}</span>
          </div>
        ))}
      </div>

      {/* Step 3: Additional Repair Approval */}
      {steps[3].completed ? (
        <div className="bg-white p-6 rounded-lg shadow mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Additional Repair Approval</h2>
          <p className="text-gray-600 mb-4">The following additional repair is recommended:</p>

          <div className="bg-gray-50 p-4 rounded-lg mb-4">
            <p className="font-medium">Screen replacement</p>
            <p className="text-gray-500">Estimated cost: ₹4,500</p>
          </div>

          <div>
            <QuickReplyChip
              label="Approve"
              onClick={handleApproveAdditional}
              isSelected={selectedRepair === 'screen_replacement'}
            />
            <QuickReplyChip
              label="Reject"
              onClick={() => setSelectedRepair(null)}
              isSelected={selectedRepair !== 'screen_replacement'}
            />
          </div>
        </div>
      ) : (
        <div className="bg-white p-6 rounded-lg shadow mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Additional Repair Approval</h2>
          <p className="text-gray-600">Waiting for technician assignment...</p>
        </div>
      )}

      {/* Step 4: Payment Confirmation */}
      {steps[3].completed && !steps[4].completed && (
        <div className="bg-white p-6 rounded-lg shadow mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Payment Confirmation</h2>
          <p className="text-gray-600 mb-4">Please confirm payment for the repair:</p>

          <div className="grid grid-cols-2 gap-2">
            <QuickReplyChip
              label="Cash"
              onClick={() => handlePaymentConfirm()}
              isSelected={false}
            />
            <QuickReplyChip
              label="Card"
              onClick={() => handlePaymentConfirm()}
              isSelected={false}
            />
          </div>
        </div>
      )}

      {/* Step 5: Invoice */}
      {steps[4].completed && (
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Invoice Generated</h2>
          <p className="text-gray-600 mb-4">Invoice details:</p>

          <div className="grid grid-cols-2 gap-4 mb-4">
            <div>
              <p className="font-medium">Invoice ID:</p>
              <p className="mt-1">{invoice?.id}</p>
            </div>
            <div>
              <p className="font-medium">Customer:</p>
              <p className="mt-1">{invoice?.customerName}</p>
            </div>
            <div>
              <p className="font-medium">Total:</p>
              <p className="mt-1 text-primary">{invoice?.total?.toLocaleString()}</p>
            </div>
            <div>
              <p className="font-medium">Items:</p>
              <p className="mt-1 text-gray-500">
                {invoice?.items?.map((item, i) =>
                  `${item.name} - ₹${item.price}`).join(', ')}
              </p>
            </div>
          </div>

          <button
            onClick={() => setShowInvoice(false)}
            className="w-full bg-primary text-white py-2 rounded-lg hover:bg-primary-text mt-4"
          >
            Download PDF
          </button>
        </div>
      )}

      <div className="mt-8">
        <button
          onClick={() => window.location.href = '/'}
          className="w-full bg-gray-100 text-gray-700 py-2 rounded-lg hover:bg-gray-200 mb-3"
        >
          Back to Home
        </button>
        <button
          onClick={() => window.location.href = '/history'}
          className="w-full bg-gray-100 text-gray-700 py-2 rounded-lg hover:bg-gray-200"
        >
          View All Bookings
        </button>
      </div>
    </div>
  );
};

const AlertsPage = () => {
  const [notifications, setNotifications] = useState([]);

  useEffect(() => {
    fetch('/api/notifications/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id: 1, channel: 'in-app' })
    }).then(r => r.json()).then(setNotifications);
  }, []);

  return (
    <div className="min-h-screen p-4 pt-20">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Notifications</h1>

      {notifications.length === 0 ? (
        <p className="text-gray-500">No notifications</p>
      ) : (
        <ul className="space-y-3 max-w-2xl">
          {notifications.map((n, i) => (
            <li key={i} className="p-3 bg-white rounded-lg shadow mb-2">
              <p className="font-medium">{n.message}</p>
              <p className="text-xs text-gray-400">{n.sent_to}</p>
            </li>
          ))}
        </ul>
      )}

      <div className="mt-6">
        <button
          onClick={() => window.location.href = '/'}
          className="w-full bg-gray-100 text-gray-700 py-2 rounded-lg hover:bg-gray-200 mb-3"
        >
          Back to Home
        </button>
      </div>
    </div>
  );
};

const AccountPage = () => {
  return (
    <div className="min-h-screen p-4 pt-20">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Account</h1>

      <div className="bg-white p-6 rounded-lg shadow mb-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Profile</h2>
        <p className="text-gray-500">Technician ID: INSTANTFIX-TECH-001</p>
        <p className="text-gray-500">Phone: 9988776655</p>
        <p className="text-gray-500">Email: ravi@example.com</p>
        <p className="text-gray-500">Status: Available</p>
      </div>

      <div className="grid grid-cols-1 gap-4 max-w-2xl">
        <div className="bg-white p-6 rounded-lg shadow hover:bg-gray-50 transition">
          <h3 className="text-xl font-semibold text-gray-900 mb-2">Settings</h3>
          <p className="text-gray-500">Notification preferences and account settings</p>
        </div>

        <div className="bg-white p-6 rounded-lg shadow hover:bg-gray-50 transition">
          <h3 className="text-xl font-semibold text-gray-900 mb-2">Logout</h3>
          <p className="text-gray-500">Logout from InstantFix</p>
        </div>
      </div>
    </div>
  );
};

export default function App() {
  const [currentPage, setCurrentPage] = useState('home');

  return (
    <BrowserRouter>
      <div className="relative">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/history" element={<HistoryPage />} />
          <Route path="/maggie" element={<MaggiePage />} />
          <Route path="/alerts" element={<AlertsPage />} />
          <Route path="/account" element={<AccountPage />} />
        </Routes>

        <BottomNav currentPage={currentPage} setCurrentPage={setCurrentPage} />
      </div>
    </BrowserRouter>
  );
}