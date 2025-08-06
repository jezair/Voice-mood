import nox

nox.options.sessions = ["lint", "test"]

@nox.session
def install(session):
    session.run("poetry", "install", external=True)

@nox.session
def lint(session):
    session.run("poetry", "run", "ruff", ".", external=True)

@nox.session
def test(session):
    session.run("poetry", "run", "pytest", "tests", external=True)
