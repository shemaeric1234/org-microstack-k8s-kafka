import { createTheme } from "@mui/material/styles";

const theme = createTheme({
  palette: {
    mode: "light",
    primary: { main: "#1b4d3e" },
    secondary: { main: "#ff7a59" },
    background: { default: "#f2f1ec" }
  },
  typography: {
    fontFamily: "'Space Grotesk', sans-serif"
  }
});

export default theme;
