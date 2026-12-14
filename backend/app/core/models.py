# Explicit imports make all MVP tables visible to Alembic.
from app.modules.auth.models import (  # noqa: F401
    Credential,
    Installation,
    LoginSession,
    SignupRequest,
)
from app.modules.awareness.models import ProgramPlan  # noqa: F401
from app.modules.awareness.records import ProgramRecord  # noqa: F401
from app.modules.maturity.action_models import ActionEvolution, ActionPlan  # noqa: F401
from app.modules.maturity.models import (  # noqa: F401
    Answer,
    Assessment,
    Domain,
    DomainNote,
    Framework,
    Question,
)
from app.modules.maturity.result_models import LocalPolicy, MaturityResult  # noqa: F401
from app.modules.organizations.models import Organization  # noqa: F401
from app.modules.users.models import (  # noqa: F401
    Department,
    Employee,  # noqa: F401
    Membership,
    User,
)
