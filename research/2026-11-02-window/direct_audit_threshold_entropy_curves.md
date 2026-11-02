# Independent audit of the compact entropy trace on threshold currents

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Source: `rank_threshold_entropy_curve_identity.md`, frozen blob
`c4c5d1b2b1ef1abc9ca39ef7848c44734756f6fc`.
Verdict: **NO_GAP_FOUND** in the CORRECTED TEC1--5 under the explicitly retained
PPA/MEC/TNC/WCP actual-law hypotheses. This is an auxiliary identity,
not a normality theorem for a source-conditioned restriction.

## A. The two-potential Jacobian and its sign

At positive physical observation, write

    C_eta,t = G_eta - j_eta,    C_eta,m = b_eta,
    j_eta = rho Cov(eta(V),V).

The ordinary Jacobian is exactly

    Jac(C_eta,C_zeta)
      = G_eta b_zeta - b_eta G_zeta
                           + b_eta j_zeta - j_eta b_zeta.

For two independent copies of the SAME posterior,

    b_eta j_zeta - j_eta b_zeta
      = (rho/2) E[(eta(V)zeta(V')-eta(V')zeta(V))(V'-V)].

Multiplication by the inverse-chart Jacobian J turns this into the
Omega term in TEC2, since the lifted pair weight is
rho J (V'-V)^2/2. There is no missing factor of two.
With rotgrad f=(f_b,-f_a),

    grad c_eta dot rotgrad t = -Jac(t,c_eta)=-eta(u)J.

Consequently replacing rotgrad c_zeta by K_zeta subtracts a term
whose sign cancels the displayed -eta(u)G_zeta J. The resulting TEC4
contains G_eta but no G_zeta. This cancellation occurs before taking
any nonsmooth hinge limit.

## B. Why compact eta pays the limiting operations

For compact smooth eta, the affine interpolant L_eta(v,v';0) is
bounded globally. If both endpoints are near its support, this follows
from the bounded slope and bounded endpoint sizes. If one endpoint is
far away, eta vanishes there and the denominator is comparable to that
endpoint size. If both endpoints are outside on the same distant side,
the interpolant is zero. PPA14 therefore gives a uniform local Lipschitz
bound for the first observed potential c_eta, not merely W1,2.

The second potential has the paid W1,2 bound and locally uniform value
convergence. The divergence representation of the Jacobian passes using
that value convergence and the weak second gradient. Source terms pass
on the ordinary region by change of variables and PPA13; this does not
assign a value to an ordinary source on collapsed pressure.

Omega for a uniformly Lipschitz hinge approximation is bounded when
eta is compact, uniformly for thresholds in a compact interval. Near
the diagonal one uses the difference expansion; a nonzero eta or eta
slope confines the relevant nearby endpoint to a compact set. Far from
the diagonal, linear growth of the hinge cancels the endpoint gap.
WCP's paid small-gap removal and the pair moment/tail bounds justify
the label-preserving limit. The finite-epsilon generator bound is used
only before cancellation, so no false uniform hinge-generator estimate
at the threshold enters the proof.

## C. Threshold differentiation and joint integrability

For ordered v<v', the derivative of Omega is respectively

    0,  -eta(v')/(v'-v),  -[eta(v')-eta(v)]/(v'-v)

below both endpoints, between them, and above both. On a compact
threshold interval the middle term integrates to at most ||eta||_infty
per pair, and the last is bounded by Lip(eta) times the interval length.
Thus the differentiated expression is locally L1 jointly in chart and
threshold without an inverse-gap moment. The absence of diagonal pair
mass, already retained explicitly in TNC, is needed here; an arbitrary
extra diagonal measure would give a threshold atom instead.

These facts establish TEC1 in the ordinary Lebesgue sense. As checks,
eta=1 gives -M_c and eta(v)=v gives -B_c after the available moment
localization. Their signs match the independently audited TNC formulas.

## D. Curve traces and what they do not supply

The full threshold current has locally absolutely continuous mass.
Hence a local normal-current curve decomposition sees the ordinary
Lipschitz chain rule for c_eta and yields TEC6. On an interval of
constant physical time, the physical position is constant as well;
the stipulated injectivity of the actual physical chart then freezes
the chart point and its mass rank on that interval. This argument does
not remove singular variation on a fat set of curve parameters having
no interval.

If eta is supported below k and c>=k, the between-endpoints term is
zero. Only pairs with both endpoints below c remain. PPA's ordinary
one-endpoint anchor removes those pairs on J>0,u>c. It makes no such
assertion on collapsed pressure J=0. Therefore TEC7--8 isolate a
specific residual leakage term, rather than proving that the ordinary
inactive set or a source-history restriction is a normal subcurrent.
The final source-conditioned curve-coupling obligation in TEC5 is
correctly retained.

## E. Correction made before the final audit freeze

The first audit draft, against `9f7b7f82cfd74364b82ba91e988e753ee53731bb`,
missed a factor/convention error in its last displayed leakage formula.
PPA lambda is the full symmetric pair measure. Therefore the leakage is

    - integral_{max(v,v')<c} secant_eta(v,v') dlambda,

or, equivalently, minus TWO times the integral over v<v'<c. The original
TEC7 used the latter ordered region without the factor two. Root caught
this, and the author corrected TEC7 to the first, symmetric expression
and explicitly fixed the full-pair convention in TEC1. This audit is now
frozen against that corrected version. TEC1--4's Jacobian and cancellation
algebra are unchanged; the ordinary vanishing and residual collapsed
pressure conclusions also survive the correction.
