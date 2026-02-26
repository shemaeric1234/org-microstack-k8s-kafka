import { useState } from "react";
import { ThemeProvider } from "@mui/material/styles";
import {
  Box,
  Button,
  Container,
  Stack,
  TextField,
  Typography,
  Paper
} from "@mui/material";
import theme from "./theme";
import { login, fetchServiceInfo } from "./api";

// These service names align with the gateway routes: /api/<service>/
const services = ["catalog", "orders", "notifications"];

export default function App() {
  // Local React state for form input, token, and response data.
  const [username, setUsername] = useState("developer");
  const [token, setToken] = useState("");
  const [info, setInfo] = useState({});
  const [error, setError] = useState("");

  const handleLogin = async () => {
    try {
      const newToken = await login(username);
      setToken(newToken);
      setError("");
    } catch (err) {
      setError("Login failed");
    }
  };

  const handleLoad = async () => {
    try {
      const results = {};
      for (const service of services) {
        results[service] = await fetchServiceInfo(service, token);
      }
      setInfo(results);
      setError("");
    } catch (err) {
      setError("Failed to fetch service info");
    }
  };

  return (
    <ThemeProvider theme={theme}>
      <Box sx={{ minHeight: "100vh", bgcolor: "background.default", py: 6 }}>
        <Container maxWidth="md">
          <Stack spacing={4}>
            <Box>
              <Typography variant="h3" sx={{ fontWeight: 700 }}>
                Org Microstack
              </Typography>
              <Typography variant="subtitle1" color="text.secondary">
                A minimal microservices playground with Django, Kafka, and React.
              </Typography>
            </Box>

            <Paper sx={{ p: 3 }} elevation={3}>
              <Stack spacing={2}>
                <Typography variant="h6">Authenticate</Typography>
                <TextField
                  label="Username"
                  value={username}
                  onChange={(event) => setUsername(event.target.value)}
                />
                <Button variant="contained" onClick={handleLogin}>
                  Get JWT
                </Button>
                {token && (
                  <Typography variant="body2" sx={{ wordBreak: "break-all" }}>
                    {token}
                  </Typography>
                )}
              </Stack>
            </Paper>

            <Paper sx={{ p: 3 }} elevation={3}>
              <Stack spacing={2}>
                <Typography variant="h6">Service Info</Typography>
                <Button variant="outlined" onClick={handleLoad} disabled={!token}>
                  Load Services
                </Button>
                {Object.keys(info).length > 0 && (
                  <Box component="pre" sx={{ m: 0, whiteSpace: "pre-wrap" }}>
                    {JSON.stringify(info, null, 2)}
                  </Box>
                )}
              </Stack>
            </Paper>

            {error && (
              <Paper sx={{ p: 2, bgcolor: "#ffeceb" }} elevation={0}>
                <Typography color="error">{error}</Typography>
              </Paper>
            )}
          </Stack>
        </Container>
      </Box>
    </ThemeProvider>
  );
}
