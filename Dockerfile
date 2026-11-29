# build
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src

COPY CalculatorApp/CalculatorApp.csproj CalculatorApp/
RUN dotnet restore CalculatorApp/CalculatorApp.csproj

COPY CalculatorApp/ CalculatorApp/
RUN dotnet publish CalculatorApp/CalculatorApp.csproj -c Release -o /app/publish

# run
FROM mcr.microsoft.com/dotnet/aspnet:10.0
WORKDIR /app

COPY --from=build /app/publish .

ENV ASPNETCORE_URLS=http://0.0.0.0:8080

EXPOSE 8080
ENTRYPOINT ["dotnet", "CalculatorApp.dll"]