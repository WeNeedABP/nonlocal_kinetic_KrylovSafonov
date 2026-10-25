# Tiled actual contact fans: fixed center range and arbitrarily small source

Version TCF1, 2026-10-25. Author: `/root/signed_flux`.
**Complete strengthened auxiliary counterexample candidate; author checked.**
This extends the separately reviewed construction in
`contact_fan_entropy_20261025.md`. The tiling idea was also independently
proposed by `/root/compactness_rigidity`; the periodic construction below
avoids velocity cutoffs entirely.

For any fixed sigma in (0,2), fixed Moreau parameters r,eta,kappa as in
CFE, and any prescribed positive absolute source, height-defect, and
full negative collision-budget bounds, one can meet all three bounds
while the actual uniform-center fan on the fixed interval
I=[-1/4,1/4] concentrates on sets of arbitrarily small spacetime area.
This does NOT survive oscillation normalization: the examples converge
to the constant one, and source divided by their small oscillation need
not be small. No quantitative opposite-extrema lemma is refuted.

## TCF1 — One periodic cell

Choose max(0,sigma-1)<alpha<1. Let mu be an even atomless Cantor
probability supported on a compact Lebesgue-null set C in[-1/4,1/4],
with the Frostman interval bound mu((y-l,y+l))<=C_alpha l^alpha
for l<=1. Its elementary construction and bound are given in CFE1.
Let rho be a nonnegative even smooth probability mollifier supported
in[-1,1]. For 0<epsilon<1/8 define on[-1/2,1/2]

    a_epsilon(y)=epsilon+(1-epsilon)(mu*rho_epsilon)(y),

and extend periodically with period one. The convolution is supported
in[-3/8,3/8], so the periodic extension is smooth, equals epsilon near
cell endpoints, and is everywhere strictly positive. It has cell
integral one and is even. Its cell mass outside C_epsilon is at most
epsilon. The measures a_epsilon(y)dy have a uniform alpha-Frostman
bound on intervals of length at most one.

Define

    P_epsilon(y)=y+1/2-integral_(-1/2)^y a_epsilon(z)dz,
    Q_epsilon(y)=integral_(-1/2)^y P_epsilon(z)dz

on the cell and periodically extend. Since a_epsilon is even and has
mass one, P_epsilon is odd and vanishes at +/-1/2. Therefore its cell
integral is zero, and Q_epsilon also vanishes at both cell endpoints.
All derivatives match periodically; P,Q are smooth periodic functions.
Moreover

    |P_epsilon|<=1,      |Q_epsilon|<=1,
    [P_epsilon]_(C^alpha(R))<=C_alpha,             (TCF1.1)
    P_epsilon'=1-a_epsilon,   Q_epsilon'=P_epsilon.

The Holder estimate follows from the uniform interval-mass bound for
separations <=1 and boundedness for larger separations. It is uniform
in epsilon, despite the diverging pointwise size of a_epsilon.

## TCF2 — Actual smooth target solutions with small absolute data

Keep 0<r<=1/8, 0<eta<1/8 and kappa=r^2/(8eta) fixed. Choose a large
odd integer N and let ell=1/(2N). The interval I=[-1/4,1/4] is then
exactly a union of N cells of period ell, with endpoints at cell
boundaries. Put

    f_(ell,epsilon)(t,x,v)
       =1-2ell^2/kappa+(ell^2/kappa)Q_epsilon(v/ell). (TCF2.1)

This is globally bounded, smooth, stationary, and independent of x.
For ell sufficiently small,

    0<1-3ell^2/kappa <= f_(ell,epsilon)
                         <=1-ell^2/kappa<1.       (TCF2.2)

Use the same constant kernel K=lambda |w|^(-1-sigma) for every N and
epsilon, and define h=-L_Kf. Then Tf=L_Kf+h is exactly the target
equation. Uniformly in epsilon,

    ||h||_infinity <=C_(sigma,alpha,lambda)
                                      ell^(2-sigma)/kappa,
    sup_v integral_R (delta_w^2 f(v))_-
                                      |w|^(-1-sigma)dw
          <=C_(sigma,alpha) ell^(2-sigma)/kappa.   (TCF2.3)

Indeed |f-1+2ell^2/kappa|<=ell^2/kappa and
[f_v]_(C^alpha)<=C_alpha ell^(1-alpha)/kappa. Split the second-difference
integral at |w|=ell. The inner power is |w|^(1+alpha), which is
integrable because 1+alpha>sigma; the outer bound is 4ell^2/kappa.
This proves both estimates, including the entire small-increment and
large-increment ranges.

Thus N can first be chosen to make the absolute source and full
negative collision budget smaller than ANY prescribed positive
bounds, and also to make the global height defect 3ell^2/kappa smaller
than any prescribed positive number. N is then fixed while epsilon
tends to zero. All parameters determining these bounds remain fixed
through that limiting family.

## TCF3 — Exact Moreau contacts over a fixed macroscopic center interval

Define

    G_(ell,epsilon)(v)=v^2/2-ell^2 Q_epsilon(v/ell).

Then

    G'=v-ell P_epsilon(v/ell),
    G''=a_epsilon(v/ell)>0.

The original function satisfies

    f(v)-(v-c)^2/(2kappa)
       =1-2ell^2/kappa
          -[G(v)-cv+c^2/2]/kappa.

Consequently its unique global Moreau maximizing velocity is exactly

    V_(ell,epsilon)(c)=(G')^(-1)(c).               (TCF3.1)

This is a smooth increasing function on the entire line. At each cell
boundary G'(v)=v, so G' maps every cell onto itself and V(I)=I. Also

    |V(c)-c|<=ell.

If ell<=r/16, all these contacts are inside the usual SEB local
windows and the fixed velocity comparison interval [-3/4,3/4]. The
global, compact-global, and local Moreau maxima therefore agree.
Their common value is at least

    1-delta,          delta=4ell^2/kappa<eta/4,    (TCF3.2)

after decreasing ell further if needed. In particular these are
actual near-high contact fans, not artificial selections close to
free transport.

The receiving deficit D_eta^+ vanishes identically because
1-f<=3ell^2/kappa<2eta. Choose any fixed B_* at least the common
pointwise source bound plus C_sigma Lambda eta r^(-sigma), and set

    t_*=3/4, x_*=0,
    0<T<=min(1/16,eta/(8B_*)).

For delta<eta/4 this is an admissible common SEB calibration interval.
The actual contact paths are the straight paths

    X_(ell,epsilon)(q,c)=-q V_(ell,epsilon)(c).

They stay inside the comparison geometry, their envelope values are
constant along each path, every-prefix calibration holds, and their
full negative collision costs obey T times the bound in TCF2.3.

## TCF4 — Fixed-mass concentration despite arbitrarily small costs

Give I normalized Lebesgue measure dc/|I|. Since c=G'(v), its actual
contact-velocity pushforward is exactly

    n_(ell,epsilon)(v)=a_epsilon(v/ell)/|I|,   v in I. (TCF4.1)

Let C_ell be the finite union of the ell-scaled, cell-translated
copies of C in I. This set is compact and Lebesgue-null. At least
1-epsilon of the measure in TCF4.1 lies in (C_ell)_(epsilon ell).
Define

    E_(ell,epsilon)={(t_*-q,x): T/2<q<T,
                      -x/q in (C_ell)_(epsilon ell)}.

For fixed ell,

    |E_(ell,epsilon)|
       =(3T^2/8)|(C_ell)_(epsilon ell)| ->0,

whereas the actual normalized fan occupation is at least

    (T/2)(1-epsilon).                            (TCF4.2)

The same change of variables gives diverging endpoint entropy and
reciprocal-Jacobian quantities, exactly as in CFE4. Therefore even a
fixed-fraction escape estimate for this unweighted actual fan cannot
follow merely from small absolute source, small absolute negative
collision cost, a fixed macroscopic label interval, and arbitrarily
near-one height. In fact |V(c)-c|<=ell can be made arbitrarily small
at the same time.

The order of choices is essential and explicit: given the absolute
bounds, choose one sufficiently large odd N; keep that ell and the
positive time T fixed; then send epsilon to zero. The concentrating
sets may be much smaller than the cell scale ell.

## TCF5 — Scope under oscillation normalization

The family has osc f<=2ell^2/kappa, and its actual source-to-oscillation
ratio is bounded below by c ell^(-sigma) for all sufficiently small
epsilon. To verify the lower bound, the first Fourier coefficient of
mu is strictly positive: cos(2pi y)>0 for |y|<1/4, and the atomless
probability gives full mass to that open interval. Hence the first
coefficient of a_epsilon is bounded below by a positive constant as
epsilon tends to zero. From Q_epsilon''=1-a_epsilon, the absolute
first coefficient of Q_epsilon is also bounded below. The constant
stable operator multiplies this Fourier mode of physical frequency
2pi/ell by -c_sigma lambda (2pi/ell)^sigma; this follows directly by
inserting the cosine into its symmetric integral. Therefore
||h||_infinity>=c ell^(2-sigma)/kappa. Division by the displayed
oscillation upper bound proves the claim. In particular this
construction does not provide an oscillation-one solution with
arbitrarily small normalized source. It also supplies no opposite
near-low family. A quantitative two-extrema growth lemma can still
use those genuinely additional conditions. The full target estimate
remains unresolved.
