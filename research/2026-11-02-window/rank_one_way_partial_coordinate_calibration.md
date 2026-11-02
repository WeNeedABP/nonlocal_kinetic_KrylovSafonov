# A one-way source can have an AC birth and singular partial-rank occupation

Date: 2026-11-02. Author: /root/rank_source.
Status: exact calibration of the limits of the new separated BV
coordinate. This is NOT an admissible stable martingale law and
NOT a counterexample to the repository's mathematical target.

## OWC1. An actual continuous-time one-way population

Let mu be any compactly supported nonatomic probability on a closed
Lebesgue-null Cantor set C. Let X_0 have law mu, and independently
let tau be exponential of rate lambda>0. Define

    V_t=0 for t<tau,       V_t=-1 for t>=tau,
    X_t=X_0-(t-tau)_+.

The paths X are continuously differentiable away from their one
velocity jump and are globally Lipschitz. V is bounded and cadlag,
and every spatial marginal is nonatomic. The true source has a dt
compensator: at each still-unconverted particle, its rate is lambda
and its mark is exactly -1. The actual postbirth continuation above
is used throughout; no forced or resampled path is introduced.

The unconverted spatial measure is e^{-lambda t} mu. The converted
one is

    M_-(t,dx)=integral_0^t lambda e^{-lambda s}
                                  mu(dx+t-s) ds.

It is absolutely continuous in x, with density

    f_t(x)=lambda integral_(x,x+t]
                          exp[-lambda(t-(y-x))] mu(dy).     (OWC1)

Tonelli proves OWC1; it also gives mass 1-e^{-lambda t}. Therefore
the whole ordinary phase population lies on the Borel graph

    u(t,x)=0 on C,       u(t,x)=-1 off C.                    (OWC2)

The outgoing absolutely continuous population gives C zero mass,
and the remaining population is supported on C. Pathwise, after a
birth, the set of ages a with X_0-a in C has Lebesgue measure zero,
so the ordinary graph also holds for almost every time on each path.

## OWC2. The separated partial coordinate is explicit and continuous BV

Choose a compact smooth eta>=0 with eta(0)=1 and eta(-1)=0,
supported strictly above -1/2. Let F_C be the continuous CDF of mu.
Then

    U_eta(t,x)=e^{-lambda t} F_C(x),
    G_eta(t,x)=-lambda e^{-lambda t} F_C(x).               (OWC3)

Here G_eta is the ACTUAL cumulative generator source: the one-way
jump removes eta weight from the unconverted population. Along a
converted first path put Y(t)=U_eta(t,X_t). Direct Stieltjes
differentiation gives

    dY=-lambda Y dt-dN_eta,
    dN_eta(t)=e^{-lambda t}
                d[F_C(X_0)-F_C(X_0-(t-tau))], t>tau.      (OWC4)

N_eta is nonnegative, continuous and finite. It is exactly the
independent-partner unweighted crossing count with eta label: the
first path crosses a stationary partner initially at X'_0, and that
partner is still unconverted at crossing time t with probability
e^{-lambda t}. Two converted paths have the same velocity -1 and
give no transverse eta-labeled crossing.

Thus the separated coordinate has the same concrete BV mechanism
as SEB: a bounded source drift plus a one-sign continuous crossing
measure. Its singular Stieltjes part is real, not a formal defect.

## OWC3. Birth is AC in the partial coordinate; occupation is singular

At an actual birth time t,

    Y(t)=e^{-lambda t} F_C(X_0).

Because mu is nonatomic, F_C pushes mu to uniform measure on (0,1).
The birth measure lambda e^{-lambda t} dt mu(dX_0) therefore pushes
to the ordinary density

    lambda 1_(0<Y<e^{-lambda t}) dt dY.                   (OWC5)

In contrast, at every ordinary t the converted spatial law is
absolutely continuous and is concentrated off C. The CDF F_C is
constant on each complementary interval of C. There are countably
many such intervals, including the exterior ones, so the converted
Y law is supported on a countable set, scaled by e^{-lambda t}.
It is singular with respect to dY at each time.

Consequently the actual family of continuous BV curves (t,Y(t))
has a locally finite normal cohort current with an AC birth measure,
while its ordinary-time occupation is singular in the partial
coordinate. Multiplication by finite-birth flags and terminal stopping
adds only the ordinary finite boundary terms. This realizes precisely
the singular-coordinate mechanism that a source-current argument
must keep, instead of discarding dN_eta by ordinary-time locality.

## OWC4. The missing target hypotheses are decisive

This law is not a martingale: its velocity drift is
-lambda 1_(t<tau), so the centered first-moment conservation used
in PPA/MEC and the actual stable model fails. Its source mark is
one-sided and atomic, and the noise stops after conversion. It has
neither the fresh diffuse even annular source nor the uniform small-
mark lower floor of the target auxiliary laws.

Accordingly the example does NOT refute a two-sided/even-source
closure in the separated coordinate. It shows that the ingredients
"continuous BV partial coordinate, finite normal source-cohort
current, AC birth, singular ordinary occupation" alone do not close.
A successful use of SEB must retain the centered momentum law,
the paired/diffuse source, the continuing lower activity, or another
genuine property not present here. No complete whole-graph exclusion
or original regularity theorem is claimed by this calibration.
