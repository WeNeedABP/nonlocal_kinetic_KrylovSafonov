# Independent audit of the retained compact-bump receiving source

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.

Candidate: `direct_compact_bump_receiving_source_hjb.md`, Git blob
`90fc6c028b1b16070805fa1c2808b113cc0e586d`.

Verdict: **PASS**, with the source-patch, stopping, and one-selected-path
qualifications stated in the candidate. This is a conditional deterministic
control estimate for an envelope of an actual classical solution. It is
not an arbitrary-source occupation estimate or a completed oscillation
reduction.

## CBA1. The receiving residual and division by the bump

Assume the candidate's nonnegativity of U globally on the receiving
velocity fiber, not just within the equation's source velocity ball.
Let phi be its compact nonnegative bump, with 0<=phi<=1 and
L_K phi>=-C_0 phi uniformly over admitted rows. The source velocity
support must be contained in the region where the original equation is
valid. At an interior minimizer v_* of U/phi, write m=U(v_*)/phi(v_*).
Then R=U-m phi is nonnegative on the entire velocity fiber and vanishes
at v_*. Because phi vanishes on J, R=U on J. Consequently

    L_K U(v_*) = m L_K phi(v_*) + integral R(v_*+w)K(w)dw
               >= -C_0 m phi(v_*) + c_J A.

Here c_J>0 follows directly from the lower stable row bound and the
fixed upper bound on increments from the bump support to J. Separation
of the two sets also keeps this selected receiving integral nonsingular.
The actual full row is used; no receiver coefficient is substituted.

If a smooth psi touches m from below in (t,x), then U-psi phi has a
local minimum zero at (t,x,v_*). Its time and spatial derivatives vanish
there. Dividing the original equation by phi(v_*) gives

    psi_t + v_* . D_x psi
       >= -C_0 m + c_J A/phi(v_*) - H/phi(v_*).

The two divisions used in CBH are valid in their indicated directions:

    A/phi(v_*) >= A,
    1/phi(v_*) = m/U(v_*) <= m/delta.

Thus psi_t+v_*.D psi+(C_0+H/delta)m>=c_J A. Replacing this
particular velocity's linear Hamiltonian by max_(v in closure V) v.D
only increases the left side. This proves the claimed viscosity
supersolution inequality, with exactly its source dependence H/delta.

The minimizing velocity is uniformly separated from the bump boundary
on every compact source patch: U>=delta and any fixed interior trial
velocity provide a finite upper bound on m, whereas U/phi tends to
infinity as phi tends to zero. Compact minimization therefore also
gives continuity of m. Continuity of A follows from bounded continuous
U on the fixed compact receiving set, as in the classical setup.

## CBA2. The Hamiltonian sign and the selected path

For initial time t_0 and backward endpoint (t,x), define the value

    V(t,x) = inf_gamma [e^{-C(t-t_0)} m(t_0,gamma(t_0))
                 + integral_(t_0)^t e^{-C(t-s)} c_J A(s,gamma(s))ds],

where gamma(t)=x and gamma'(s) belongs to closure V. On a short last
interval, gamma(t-dt)=x-v dt. The dynamic programming expansion is

    V = inf_v [V-dt(V_t+v.D V+C V)+dt c_J A] + o(dt).

It yields V_t+max_v v.D V+C V=c_J A, not the opposite Hamiltonian.
The bounded compact velocity set gives a Lipschitz Hamiltonian. The
usual elementary viscosity comparison on a buffered cylinder, with
the prescribed initial and actual exit boundary values, therefore
gives m>=V. Equivalently, this follows by polygonal control dynamic
programming and the corresponding subsolution comparison. One can
first restrict to a smaller compact cylinder and then exhaust the
admissible patch; no inaccessible boundary value is set to zero.

An epsilon-minimizing path has full discounted cost at most
V(t,x)+epsilon<=m(t,x)+epsilon. The initial or exit value is
nonnegative. Since e^{-C(t-s)}>=e^{-Ch}, this gives precisely

    integral A(s,gamma(s))ds <= c_J^{-1} e^{Ch}[m(t,x)+epsilon].

For an exiting path the integral is only over its actual stopped
segment. A full interval of length h requires the path to remain in
the source patch; the candidate explicitly states this distinction.
Compactness and exact attainment are unnecessary because epsilon
minimizers suffice. No smooth feedback minimizer is assumed.

## CBA3. What the estimate controls

For any a>0, the selected path spends at most
c_J^{-1}e^{Ch}[m(t,x)+epsilon]/a units of time where A>a.
At each remaining time the velocity set in J on which U>b has
Lebesgue measure at most a/b. This is an exact receiving-velocity
consequence at the selected spatial position.

It does not give a family of spatial curves with a controlled
Jacobian, an estimate along an arbitrarily chosen curve, or overlap
between the curves selected for complementary deficits. In particular,
the source cost may be small along two disjoint moving spatial sets.
The full time interval, source forcing H/delta, and source-patch
boundaries remain visible in any application. No additional material
gap was found in CBH1--3.
