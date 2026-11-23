# The weighted-base source pays both marginals of the actual posterior pair

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **WPM37**.
Status: proved exact source-marginal identity and intrinsic-floor
continuation. No posterior-pair physical history, complete current,
or whole-copy payment is asserted.

## 1. Exact weighted objective and sources

Read IPF35 `70e26e371c0f9e102cdb6995ff78046a0bc8a26f` with its
matching audit `e6c6f608ad3b0cdbf485434f654274cbfa738f37`;
IPJ37 `dbab1a19e0c740898338632ca84c38be0a37c33e`; IFL37
`e627cd588e8adbd65ec8c1671442d770280ae0ad`; IBA37
`2083e2fc40c3444ef627b392fa455475064c4f35`; and LCP37
`a2e3c5c89d39451b0cd822ef9924c5cdfd30816e`.
The full texts and their recorded original source dependencies
were read. This note uses the weighted objective itself; it does
not borrow optimality from an unweighted-base law.

Fix r>1, ell=c-r>=1, 0<p<=1/2, k=r+ell/p. On one actual
source-feasible law put

    b=u_0^r+u_1^r, P=K(b mu), a_i=K(u_i^k mu), x_i=a_i/P,
    R_i=P x_i^p, N=int sum_i R_i,
    T_*=(1-p)sum_i x_i^p, T_i=p x_i^(p-1).

All caps satisfy u_i=1-f_i/H, u_0u_1=0. At a non-plateau
source let j(z) be its active color, so b=u_j^r. Define the
nonnegative full curvature cost

    J(z)=J_(j(z))(z),       U(z)=u_(j(z))(z)>0.

Zero-weight plateaus may be assigned arbitrary values to J/U;
all formulas below are interpreted through their displayed
weighted powers, which vanish there. The actual full J_i includes
all original stable marks.

## 2. Literal posterior pair and both source prices

At a fixed covariance and output y, let

    Q_i(dz|y)=K(y-z)u_i(z)^k mu(dz)/a_i(y),
    Q_b(dz'|y)=K(y-z')b(z')mu(dz')/P(y),
    dPi_i=R_i(y)dy Q_i(dz|y)Q_b(dz'|y).                   (M1)

This is the conditional independent pair of the two ACTUAL
observation posteriors. It is not the independent product of two
physical histories. Its total mass is N_i, and its two marginals
are exactly R_i Q_i and R_i Q_b.

The nonnegative source price contributed by the active field is

    pi_base(z)=r U(z)^(r-1)phi_*(z)/H,
    pi_col(z)=k U(z)^(k-1)phi_(j(z))(z)/H,
    phi_j=K^*T_j.                                       (M2)

Fubini and the literal marginal identities give the EXACT formulas

    int pi_col J dmu
       =(kp/H)sum_i int Pi_i J_i(z)/u_i(z),
    int pi_base J dmu
       =[r(1-p)/H]sum_i int Pi_i J(z')/U(z').              (M3)

For the first identity use u_i^k T_i=p R_i Q_i at the joint
source/output level. For the second use T_*=(1-p)sum_i x_i^p
and b=u_j^r. The inverse source features in M3 are literal:
u_i^k/u_i=u_i^(k-1) and b/U=U^(r-1). No probability weight
or covariance factor has been moved across an actual action.

The original source inequality A_q f_i+delta J_i<=C_s therefore
supplies, before the ordinary scalar forcing,

    delta/H sum_i int Pi_i
          [kp J_i(z)/u_i(z)+r(1-p)J(z')/U(z')].           (M4)

Its scalar forcing is bounded by 2c C_s M/H as in IPJ. The
positive pair source in M4 may be restricted to any measurable
opposite-color packet without replacing either actual posterior.
The restricted marginals are submeasures of the displayed actual
marginals, so this only lowers a nonnegative resource.

If r=ell=c/2 with c>=4 and p<=1/2, then both kp=ell+rp and
r(1-p) are bounded below by c/4. Thus both opposite-color
curvature slots are paid at scale c/H. This is a specific
resource of the weighted base; it is absent from the bare
unweighted-base derivative, which has no base field source.

## 3. Relation to the exact observed Fisher pair

Let xi(z)=Gamma^(-1/2)(y-z), m_i=E_(Q_i)xi and
m_b=E_(Q_b)xi. The Gaussian derivative in a covariance direction
2LL^T is exactly

    dN(Gamma+2sLL^T)/ds|_(s=0)
      =p(1-p)sum_i int R_i
                |L^T Gamma^(-1/2)(m_i-m_b)|^2dy.           (M5)

Jensen bounds this by

    p(1-p)sum_i int Pi_i
           |L^T Gamma^(-1/2)(xi(z)-xi(z'))|^2.             (M6)

The pair in M6 is exactly M1, so the original source weights
M3 match its two actual marginals. Pointwise native inequalities
for opposite-color source pairs can be integrated against this
pair directly. Bounds that require an actual pair of Markov
histories cannot be imported, because M1 is a posterior pair.

M6 is an upper bound and includes same-color pairs as well.
Native opposite-color logarithmic geometry does not by itself
pay the same-color part, the displayed Gaussian score, or the
entire physical receiving current.

## 4. Exact intrinsic-floor continuation with a paid baseline

For e=exp(-L_0/p), B=e^p=exp(-L_0), define

    a_(i,e)=a_i+eP, R_(i,e)=P^(1-p)a_(i,e)^p,
    T_(i,e)=p(a_(i,e)/P)^(p-1),
    T_(*,e)=(1-p)sum_i(a_(i,e)/P)^p
                         +e sum_i T_(i,e)-2B.             (M7)

The last term is part of the true source derivative and cannot
be dropped. Add back its exact covariance-independent baseline:

    N_tilde=N_e+2B U_r,       U_r=int b dmu.                (M8)

At fixed p,L_0 the two signs of the actual U_r derivative and
its full receiving/source ledger are paid by MPB at O(r/H),
including its explicit entrance defect. Hence the change in M8
costs O(B r/H) in calendar variation, with all original row
constants retained. Its covariance copy is exactly unchanged.
This is a post-analysis identity; actual raw optimality for N_e
does not become optimality for N_tilde. Their raw-value difference
has the same paid full-curvature bound if that comparison is used.

Use the ACTUAL base posterior Q_b and the real-colored
subprobability posterior

    Q_(i,e)^real(dz|y)=K(y-z)u_i(z)^k mu(dz)/a_(i,e)(y),
    dPi_(i,e)^real=R_(i,e)dy Q_(i,e)^real(dz|y)Q_b(dz'|y).
                                                               (M9)

Its first marginal is exactly R_(i,e)Q_(i,e)^real. Its second
marginal is R_(i,e)[a_i/a_(i,e)]Q_b, bounded by R_(i,e)Q_b.
Consequently the corrected source price of N_tilde satisfies

    int pi_col,e J dmu
       =(kp/H)sum_i int Pi_(i,e)^real J_i(z)/u_i(z),
    int pi_base,tilde J dmu
       >=[r(1-p)/H]sum_i int Pi_(i,e)^real J(z')/U(z').     (M10)

The nonnegative additional e sum T_(i,e) base source in M7
is retained and has not been used for M10. Returning from
N_tilde to the original N_e subtracts only the declared MPB
baseline resource in M8; it is not a hidden free source gain.

The exact floored Fisher vector has the identity

    m_(i,e)-m_b
       =int Q_(i,e)^real(dz|y)[xi(z)-m_b],                (M11)

because the e b source component cancels against m_b. Cauchy
and the subprobability mass at most one therefore bound its
squared norm by the Pi_(i,e)^real version of M6. Thus M10
matches the actual floored Fisher pair, not an artificial
colored population added for an estimate.

## 5. Exact limitations for a whole copy and a full current

Equations M3 and M10 are identities at the OLD covariance used
by the actual physical source current. They hold mathematically
at every positive covariance, but that does not provide the
actual source budget again at each receiving covariance.
The literal whole copy integrates its optimized Fisher expression
along Gamma+2sLL^T, as in LCP. Its pair and source tests change
with s. A comparison between those weights and the old-covariance
resources is still necessary; no such transfer is inferred here.

Likewise the weighted base has a genuine live receiving term,
including its base-height/decision cross. M4 or M10 must not be
spent both on that term and on a copy estimate. The full rough
row, all mean-changing branches, constant joint resources, and
actual signed raw-dual price remain in the complete IPF current.

The new usable fact is the exact two-marginal source matching.
It supports a concrete test of native opposite-color pair geometry
on the weighted objective's own source-feasible law. It does not
by itself prove that geometry pays the Gaussian score, the
high-feature copy, or the complete selected current.
