# Two exterior cemetery velocities conserve both moments exactly

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary refinement; independent audit requested.
This refines FSC's own-chart construction. Its raw completed hinge is
convex, with no added time-only correction. All auxiliary transfers
remain explicit signed sources; no original process or entropy-source
positivity is asserted for the completed law.

## TCM1. Data and the two signed base sources

Use exactly FSC1's nonnegative phase measure nu_t, supported in
|x|<=Q and |v|<=R, its two finite signed sources

    partial_t rho+partial_x j=q,
    partial_t j+partial_x P=b,

and its finite physical threshold current and positive pair-pressure
bound. Endpoints and time-atom versions are those in FSC1. Fix M>R.
Define the TWO finite signed spacetime base measures

    q_+ = (q+b/M)/2,
    q_- = (q-b/M)/2.                                (TCM1)

They obey q_++q_-=q and M(q_+-q_-)=b. Their total variations satisfy

    |q_+|+|q_-| <= |q|+|b|/M                       (TCM2)

as measures, by the triangle inequality. The subscripts here denote
cemetery VELOCITY signs, not Jordan positive/negative parts.

For epsilon in {+1,-1}, set c_epsilon=epsilon M and split
q_epsilon=q_epsilon^+-q_epsilon^- by its Jordan decomposition. Define

    C_t^epsilon
      = integral_(0<s<=t) delta_(y+c_epsilon(t-s)) q_epsilon^-(ds,dy)
         +integral_(t<s<T) delta_(y+c_epsilon(t-s)) q_epsilon^+(ds,dy).

Both C^epsilon are positive. As in FSC2, testing directly along the
lines gives

    partial_t C^epsilon+c_epsilon partial_x C^epsilon
                                                =-q_epsilon. (TCM3)

Each positive source is filled backward; each negative source is
continued forward. These are auxiliary deterministic measures built
from the source data, without a conditioning operation on an actual
physical law.

## TCM2. Exact conservation and the raw convex hinge

Set

    nu_t^tot=nu_t+C_t^+ delta_M+C_t^- delta_(-M),
    rho^tot=rho+C^++C^-,
    j^tot=j+M C^+-M C^-,
    P^tot=P+M^2(C^++C^-).

Using TCM1--3 gives exactly

    partial_t rho^tot+partial_x j^tot=0,
    partial_t j^tot+partial_x P^tot=0.              (TCM4)

The total mass is constant:

    M_0=m_0+q_+^+((0,T)xR)+q_-^+((0,T)xR)
        <=m_0+|q|((0,T)xR)+|b|((0,T)xR)/M.         (TCM5)

All positions remain in |x|<=Q+MT and all velocities in [-M,M].
The source atoms in both mass and momentum cancel at their actual
spatial source points. There is no omitted finite time-diagonal
correction and no required first moment of an unbounded exit mark.

The raw hinge

    H(t,x)=integral (x-y)_+ rho_t^tot(dy)

therefore has distributional Hessian

    D^2H=[[P^tot,-j^tot],[-j^tot,rho^tot]]>=0.       (TCM6)

It is convex, with bounded gradient on finite windows. The auxiliary
mass and momentum conservation are the complete reason for this
convexity; the original active weighted law may conserve neither.

## TCM3. Both mixed interactions have a direct positive payment

The current to be lifted remains the given ACTIVE physical threshold
current. Its active-active Hessian product is exactly FSC8--9 and
is paid by the same positive pair-pressure bound. There is no
cemetery-cemetery product, because no cemetery horizontal current is
being substituted for the given active current.

For a complete line ell_+(t)=y+M(t-s), FSC10 gives

    integral_0^T integral g(x-ell_+(t))(M rho-j)
                                                 <=m_0+|q|. (TCM7)

For the opposite line ell_-(t)=y-M(t-s), the same continuity test
with the increasing CDF G yields

    integral_0^T integral g(x-ell_-(t))(M rho+j)
      = integral G(x-ell_-(T))rho_T
          -integral G(x-ell_-(0))rho_0
          -integral G(x-ell_-(t))q
                                                 <=m_T+|q|. (TCM8)

Both integrands are nonnegative because |j|<=R rho and M>R.
All source times and points are allowed; the bounds are uniform in
those parameters. Dominate each half-line completion by the complete
lines from |q_epsilon|. After the synchronized spatial convolution,
Tonelli and TCM7--8 give

    integral C_e^+(M rho_e-j_e)
       +integral C_e^-(M rho_e+j_e)
      <= (|q_+|+|q_-|)(m_0+m_T+2|q|),              (TCM9)

where every unqualified source variation on the right denotes its
total mass on the fixed strip. The intentionally loose common bound
suffices; there is no product of signed source measures on the left.

The moment Hessian of a cemetery velocity c acting on the active
horizontal threshold current is

    C_e^epsilon integral 1_(v<a)(v-c)(-c,1)nu_e(dv).

Integrating |a|<=L bounds its norm by C_L(1+M) times the corresponding
positive expression in TCM9. Thus both mixed terms have finite mass
uniformly in the spatial observation scale. Source time atoms are
already included in the moving-CDF identity and in these line measures.

## TCM4. The normal lift and the exact phase-source convention

Smooth H and the ENTIRE given physical current/boundary synchronously
in x, then in t with the sequential diagonal from FSC6. There is no
E correction term to estimate in this refinement. The active-active
and two active-cemetery estimates give a uniform bound for

    (Id+D^2H_(e,d)) H_(nu,e,d).

The vertical component and the zero-current boundary keep their
given finite mass bounds. The maps Id+grad H_(e,d) are injective with
1-Lipschitz inverses and uniformly bounded local displacement.
Normal-current compactness and the same convex-resolvent pushback
argument therefore produce a finite own-chart normal lift of the
given active current. This applies to FSC7's actual FPE current in
exactly its retained hypotheses and fixed-h scope.

There is an explicit phase description of the auxiliary contribution:

    (partial_t+v partial_x)
        [C^+ delta_M+C^- delta_(-M)]
                    =-q_+ delta_M-q_- delta_(-M).   (TCM10)

For any bounded velocity test eta, its extra source is

                    -eta(M)q_+-eta(-M)q_-.

The choices eta=1 and eta=v are exactly the two cancellations in
TCM4. For other tests these terms remain and may have either sign.
In particular the completed law has no asserted full stable row,
martingale representation, or nonnegative convex-entropy production.
A later source argument must retain TCM10 together with the actual
active source, not erase it because the first two moments cancel.

## TCM5. What this refinement does and does not resolve

TCM removes FSC's time-only convex correction and pays the mixed
mass by TWO separated constant velocities. It supplies exact mass
and momentum conservation for the auxiliary completion, including
singular source times. This may simplify subsequent chart identities.

It does not resolve the old-chart transition. Positive spatial
observation mixes nearby velocities and unequal entropy weights;
even bounded weights and bounded velocities can create an unbounded
Euclidean chart derivative. The raw conservation in TCM4 does not
eliminate that near-gap mixture or identify source-cohort restrictions.

Likewise the explicit signed transfers in TCM10 are not original
receiving events. Their contribution to any compact-entropy chain
or Hamiltonian work must be calculated. Neither old TEC's pair
identity nor its positive source-cohort interpretation has been
transferred to this new chart here. The signed communication and
additive-constant entropy gates remain open.

Source: `entropy_finite_source_cemetery_chart.md`,
`e05bec448a782fb86581c9003fc9c993991c57ca`, independently audited in
`trace_audit_finite_source_cemetery_chart.md`,
`989b7fed299378a33729b2e26c748f2b5ff9109e`. The new step is the exact
two-source linear system TCM1, followed by the reflected moving-CDF
payment and the retained phase source TCM10.
