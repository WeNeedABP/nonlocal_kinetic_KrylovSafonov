# Cauchy raw reciprocal shells: an interior classical estimate without path equivalence

Date: 2026-10-30. Author: `/root/receiver_trace`.
Status: complete compact-interior proper-class candidate; independent
audit requested. Uniformity up to the original final time is NOT
claimed. The unrestricted target remains unresolved.

Sources read in full:

* SCH, `trace_sparse_spectrum_holder_class.md`,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`, with the saved independent
  communication and original-classical realization audits;
* RMT, `trace_raw_mark_reciprocal_entropy_threshold.md`,
  `1b87ba6ae74a1c561ddf2237eab22ac663c9e264`;
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`;
* RAD, `trace_raw_focal_actual_path_singularity.md`,
  `38e182709255bf91664b02ad65ee65b6b9835bba`, only for the contrast
  of scopes in the final section, not as a proof input.

## CRH1. Exact local theorem and its time-boundary limitation

Set d=1 and sigma=1. Fix a positive live velocity interval J compactly
contained in (0,1), `a0>epsilon>0`, and a fixed odd B large enough
for SCH/BCS with digit cost D=1 and with `Q=B^(1/2)>4`. Put

    n_j=kappa B^j,       M_j=n_j^(1/2),        kappa>0.

Suppose that the original multiplier on the live cone is exactly

    k(t,x,v,w)=v^3{a0+epsilon sum_j
      cos(n_j t+m_j(x)/v+theta_j) 1_(1<M_j|w|/v^2<2)},  (CRH1.1)

where the m_j are arbitrary measurable finite real functions and
theta_j are arbitrary constants. Equality almost everywhere in base
and mark is enough for the PDE statement. Outside this live cone
the original multiplier may have any supplied extension satisfying
the authoritative stable bounds. Its values there are not used as
equation bases in this theorem. The full original receiving strip
and the bounded original source are retained.

For every compact original box

    [t_-,t_+] x [x_-,x_+] x J1
                 compactly contained in (0,1) x (-1,1) x J,

there are gamma in (0,1) and C finite such that every bounded
original classical solution satisfies

    ||f||_(C^gamma on that box)
       <=C [||f||_(L_infinity(Domain))
                                      +||h||_(L_infinity(Q))]. (CRH1.2)

The exponent and constant depend on the fixed structural data and
the box/cone margins, but NOT on kappa, the m_j, their variation,
or the phases. No countable-reset assumption is needed for this
direct classical argument, and no construction of an original law
for arbitrary clocks is asserted.

In particular the constant is allowed to depend on `1-t_+`. The
coordinate swap below makes the original time a new spatial
coordinate. Its compact-interior estimate does not automatically
extend uniformly to the original final-time edge t=1. That boundary
interface remains outside the present theorem.

## CRH2. Exact classical coordinate swap and harmless exterior cutoff

Use new time s=x, new position y=t and new velocity r=1/v. On the
positive live cone define

    u(s,y,r)=f(y,s,1/r),
    a(s,y,r,z)=a0+epsilon sum_j cos(n_j y+m_j(s)r+theta_j)
                                              1_(1<M_j|z|<2).

RCG's exact PV calculation at sigma=1 gives

    (partial_s+r partial_y)u = L_q u+r h(y,s,1/r),
    q(s,y,r,z)=a(s,y,r,rz/(r+z)).                       (CRH2.1)

There is no Jacobian factor at this order. This identity includes
the reciprocal principal-value drift; it does not incorrectly set
that drift to zero. The only exceptional single receiving mark
has zero Levy measure.

The function u is bounded on the full receiving r line, assigning
any bounded value at r=0. If one wants a globally classical receiving
test, choose a fixed smooth velocity cutoff equal to one on the
larger reciprocal cone used in the local estimate and supported
strictly inside the positive reciprocal live interval. Replace u
by this cutoff times u, denoted again by u. Its supremum remains
at most A=||f||infinity. At equation bases in the smaller cone this
changes L_q only at marks a fixed positive distance from zero.
Because q is globally between a0-epsilon and a0+epsilon at sigma=1,
the extra source is bounded by C A. Thus on the local equation box,

    (partial_s+r partial_y)u=L_a u+B u+g,
    B=L_q-L_a,       ||g||infinity<=C(A+||h||infinity).  (CRH2.2)

The cutoff avoids imposing any new regularity on the original far
velocity data or on its behavior as |v| tends to infinity. It does
not change the desired interior values.

The target coefficient a has a SUPPLIED global SCH representation:
its spatial frequencies are +-kappa B^j, its velocity frequencies
are +-m_j(s), and its per-mark Fourier measure has variation at
most epsilon. Extend the measurable clocks arbitrarily at unused
new times. Hence the audited SCH classical estimate applies to
equation CRH2.2 once the displayed source is bounded. This use does
not require a Fourier representation of q.

## CRH3. The raw comparison has logarithmic order

Fix gamma in (0,1), no larger than SCH's exponent. Let the equation
base (s,y,r) lie in a compact positive reciprocal cone, and suppose
the velocity section has Holder seminorm at most H on the interval
of radius delta around r. Here `0<delta<=delta0`, with delta0 fixed
by the outer cone. The whole receiving function has supremum at
most A. Then

    |B u(s,y,r)|
       <=C A delta^(-1)
                  +C_gamma A[1+log(1+H/A)]             (CRH3.1)

when A>0, with the zero function handled separately. Constants are
uniform in kappa, all phases and clocks.

To prove it, marks of size at least a fixed multiple of delta cost
at most C A/delta, by the global boundedness of a and q. On the
remaining marks RMT2's mismatch strips E_j(r) are disjoint, each has
Cauchy mass bounded by C, and its marks have size comparable to
M_j^(-1). At each such mark the receiving increment is bounded by

    min(2A,H |z|^gamma).

Consequently the small-mark difference is at most

    C epsilon sum_(M_j>=c/delta) min(A,H M_j^(-gamma)).  (CRH3.2)

Since the M_j form a geometric sequence with fixed ratio Q, split
the sum at M=(H/A)^(1/gamma). Below this threshold each summand is
at most A, and there are at most
`C_gamma[1+log(1+H/A)]` such retained shells. Above it the geometric
tail is at most C_gamma A. A possible shell intersecting the split
or the small-mark cutoff is absorbed in the same constant. This
proves CRH3.1. It also proves absolute convergence of B on every
locally C^gamma bounded receiving function.

Only the comparison operator has this logarithmic bound. Neither
of the order-one principal operators is asserted to be defined on
an arbitrary C^gamma function; their classical values in CRH2
are supplied by the original solution and its exact transformation.

## CRH4. The interior SCH estimate with explicit margin loss

Choose nested ordinary rectangular boxes Omega_r, `1<=r<=2`,
compactly contained in the transformed equation domain and positive
live reciprocal cone. Their centers are fixed and their half-widths
are fixed multiples of r. Let

    H(r)=[u]_(C^gamma(Omega_r)).

The function is classical on a neighborhood of the closure of
Omega_2, so H(2) is finite for this individual solution; no uniform
bound on it is assumed.

For `1<=r<R<=3/2`, put delta=R-r and use the intermediate box at
radius (r+R)/2. Applying SCH after kinetic/Galilean normalization on
cylinders of kinetic radius c delta contained in the intermediate
box gives

    H(r)<=C delta^(-2)
       [A+||B u+g||_(L_infinity(Omega_((r+R)/2)))].      (CRH4.1)

Here is a direct accounting for this power. At sigma=1, the time
and velocity scales are c delta and the spatial scale is (c delta)^2.
The velocity centers stay in a fixed compact interval, so choosing
c small also contains their Galilean spatial drift in the box.
SCH's normalized gamma seminorm gives a factor at most C delta^(-2gamma),
and its normalized source factor is c delta, which may be discarded
in an upper bound for delta<=1. Every sufficiently close pair of
points is in one such interior cylinder; pairs at Euclidean distance
at least c' delta^2 are bounded directly by 2A divided by that
distance to the gamma power. Since gamma<1, delta^(-2gamma)<=delta^(-2).
The fixed box margins permit the needed time placement, and its
global receiving strip is contained in the original transformed
time-position domain. Thus no unproved boundary estimate is used.

For a base in the intermediate box, all velocity marks of size at
most c delta remain in Omega_R at the same time and position.
CRH3 therefore applies with H=H(R). Combining it with CRH2 and
CRH4.1 yields

    H(r)<=C delta^(-3)
          [F+A log(1+H(R)/A)],
    F=A+||h||infinity.                                 (CRH4.2)

If F=0 the conclusion is immediate. Otherwise divide u and the
source by F. Since `a log(1+x/a)` is increasing in a>0, the fact
that A/F<=1 bounds the normalized logarithmic term by
`log(1+H(R)/F)`. Thus for the normalized seminorm, still denoted H,

    H(r)<=C delta^(-3)[1+log(1+H(R))].                 (CRH4.3)

## CRH5. The logarithm is absorbed by a complete nested-box iteration

For any 0<eta<=1 and x>=0,

    log(1+x)<=eta x+log(1/eta).

Fix theta=2^(-6) and in CRH4.3 take
`eta=theta delta^3/max(C,1)`. Enlarging fixed constants if necessary,

    H(r)<=theta H(R)+C_theta delta^(-4),              (CRH5.1)

because `delta^(-3)[1+|log delta|]` is bounded by a constant times
delta^(-4) on (0,1].

Let `r_l=1+(1/2)(1-2^(-l))`, so r_0=1 and r_l increases to 3/2.
Iterating CRH5.1 through m boxes gives

    H(1)<=theta^m H(r_m)
                        +C sum_(l=0)^(m-1) theta^l 2^(4l).

The last series converges since theta times 16 is less than one.
The first term tends to zero because H(r_m)<=H(2)<infinity for the
individual classical solution. Therefore H(1)<=C independently of
that initial large classical seminorm. Undoing the normalization
gives `H(1)<=C F`; adding the bounded supremum yields the full
local C^gamma norm.

A finite covering of the chosen compact transformed box, followed
by the smooth locally bi-Lipschitz coordinate map `(s,y,r)=(x,t,1/v)`,
proves CRH1.2. This completes the compact-interior theorem.

## CRH6. Consequences and unfilled interfaces

At sigma=1 the raw reciprocal path law in RAD can be mutually
singular to its sparse target, while the corresponding original
classical PDE still has the compact-interior estimate proved here.
Thus losing path equivalence is not itself a successful classical
counterexample mechanism. The logarithmic-order comparison is
enough for this local a priori estimate even though it is not enough
for a finite path entropy.

The estimate is uniform in arbitrarily fine raw mark shells and
arbitrary measurable clock placement, but depends on the compact
original time margin. No final-time outflow-boundary argument has
been supplied after the swap, so the full RSH geometry uniformly
up to original t=1 is not claimed here. No estimate for sigma>1 is
claimed either: the raw difference then has a positive lower order,
and using this interpolation route would require a sufficiently
large target regularity exponent that has not been established.

The authoritative problem permits general kernels with none of this
reciprocal sparse structure. It remains unresolved.
