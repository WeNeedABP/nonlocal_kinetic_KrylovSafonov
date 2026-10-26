# One-sided transpose defect: positive Kolmogorov envelopes close the energy route

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete new proper-subclass candidate; independent audit requested.

The new point is that only an upper bound on the distribution L*1 is
required. Its negative part may be an unbounded or singular measure.
The proof uses that negative part as positive energy, and absorbs the
negative truncation defect through a positive constant-coefficient
Kolmogorov resolvent. It does not require an Hs sector estimate.

## OSD1. Hypothesis and conclusion

Use the exact target, with sigma=2s in (0,2). Assume a global phase-space
extension of the increment-even stable kernel as in BAH and BDH, such that
for almost every (t,x), in distributions in v,

    D_(t,x):=L_(t,x)^*1 <= M,       M>=0.                (OSD1.1)

Thus for every nonnegative compact smooth eta,
integral L_(t,x)eta(v)dv<=M integral eta(v)dv. No lower bound on D is
assumed. Then the exact target-shaped interior Holder estimate holds,
with constants depending only on d,s,lambda,Lambda,M.

The condition is genuinely additional. Distributional full balance is
the case D=0, and the bounded-defect subclass BDH is included. Arbitrary
target kernels need not satisfy a structural one-sided bound.

## OSD2. The negative defect has a uniform H1 trace bound

Put mu_(t,x)=M dv-D_(t,x), a positive Radon measure. Positivity of this
distribution supplies the measure; its integrals against compact tests
are measurable in (t,x), directly from the kernel definition.

Let eta_(z,r) be a nonnegative smooth cutoff, equal to one on B_r(z),
supported on B_(2r)(z), obtained by rescaling a fixed test. Increment
evenness and the upper stable bound give

    integral |L eta_(z,r)|dv <= C Lambda r^(d-sigma).

Indeed the L1 norm of the symmetric second increment is bounded by the
minimum of C r^d and C |w|^2 r^(d-2), which can be integrated in w.
Consequently, uniformly in z,(t,x),

    mu(B_r(z))<=C[M r^d+Lambda r^(d-sigma)], 0<r<=1,
    sup_z mu(B_1(z))<=C(M+Lambda).                      (OSD2.1)

These estimates imply

    integral |phi|^2 dmu<=C_(d,s,M,Lambda)||phi||_(H_v^1)^2
                  for every compact smooth phi.       (OSD2.2)

Here is a direct trace proof. Write the positive Bessel resolvent kernel

    B_2(z)=integral_0^infinity e^(-r)(4 pi r)^(-d/2)
                                      exp(-|z|^2/(4r))dr.

Decompose the Gaussian convolution with mu into annuli of radii 2^k sqrt(r).
For 0<r<=1, OSD2.1 and the Gaussian annular decay give a bound
C(r^(-sigma/2)+1). The bound on unit balls handles the larger annuli and
r>=1. Since sigma<2, integration in r yields

    sup_z integral B_2(z-v)mu(dv)<=C.                   (OSD2.3)

The symmetric kernel B_2 on L2(mu) has operator norm at most C by Schur's
test. Since it is the product of two Bessel kernels of order one, this
is exactly the squared norm of the trace map
(1-Delta_v)^(-1/2):L2(dv)->L2(mu). Duality, initially for compact smooth
tests, proves OSD2.2. This argument works in every d, including the bounded
or logarithmic Bessel kernels in dimensions one and two. No density of mu
or absolute-continuity premise is used.

## OSD3. Classical subsolution energy and a finite-order source

Let G>=0 be a compact classical phase truncation on I=(a,b), with G(a)=0,
satisfying

    (T-L)G<=H0,       H0>=0 in L2,

with phase support in a fixed bounded set and time length at most one.
The smooth convex approximations used in OSD7 have these properties.
The exact jump product identity yields

    -integral (LG)G
       =(1/2)integral Gamma(G)
                    -(M/2)||G||_2^2+(1/2)integral G^2 dmu.

Multiplying the subsolution inequality by G and using Gronwall gives

    sup_(t in I)||G(t)||_2^2+||G||_(L2_(t,x)H_v^s)^2
                  +integral_I integral_x integral G^2 dmu dt dx
       <=C_M ||H0||_2^2.                              (OSD3.1)

All constants in this paragraph may also depend on the fixed support
geometry and ellipticity tuple. The sign of the mu term is favorable.

The same product identity, paired with a compact smooth phi, gives

    <LG,phi>
       =-integral G Lphi-integral Gamma(G,phi)
                    +M integral Gphi-integral Gphi dmu. (OSD3.2)

The outgoing estimate ||Lphi||_2<=C||phi||_(H_v^2) is DDR3.2, which uses
only second increments and the upper stable bound. The Gamma term costs
the Hs energy of G and the Hs norm of phi. Finally OSD2.2 gives

    |integral Gphi dmu|
       <=(integral G^2 dmu)^(1/2) C||phi||_(H_v^1).

Apply these inequalities at each (t,x), then integrate. They show

    ||LG||_(L2_(t,x)H_v^(-2))<=C_M ||H0||_2.            (OSD3.3)

Thus the negative measure in D creates a controlled source of finite
velocity order. It is not replaced by an unjustified bounded multiplier.

## OSD4. A positive kinetic resolvent bounded from H_v^(-2) to L2

On all of R_t x R_x^d x R_v^d put

    P=T-Delta_v+1.

Its causal inverse has a positive Kolmogorov heat kernel, multiplied by
e^(-r), and maps a finite positive measure to a positive L1 function or
positive distribution, of total mass no larger than the source mass.
For the source class needed here,

    ||P^(-1)A||_2<=2||A||_(L2_(t,x)H_v^(-2)).           (OSD4.1)

An explicit Fourier-Schur proof avoids a maximal-regularity citation.
Write A=(1-Delta_v)h, so ||h||_2=||A||_(L2 H_v^(-2)), and Fourier transform
in x,v only, with variables xi,eta. Then

    g_hat(t,xi,eta)=integral_0^infinity k_xi(r,eta)
                                   h_hat(t-r,xi,eta+r xi)dr,
    k_xi(r,eta)=(1+|eta+r xi|^2)
                 exp[-r-integral_0^r|eta+u xi|^2du].

For fixed xi the nonnegative kernel, acting on (t,eta), has row integral
one: the integrand is minus the r derivative of the displayed exponential.
Its column integral, after eta'=eta+r xi, is

    (1+|eta'|^2)integral_0^infinity
                   exp[-r-integral_0^r|eta'-u xi|^2du]dr<=4,

because completing the square gives
integral_0^r|eta'-u xi|^2du>=r|eta'|^2/4. Schur's test and Plancherel prove
OSD4.1. These calculations also specify the causal inverse distributionally
for the finite-order sources in this note. No coefficient from L enters P.

## OSD5. Removing the negative truncation measure by a positive envelope

Extend G by zero outside I, including after b. In distributions write

    TG=LG+H0-nu,

where nu is nonnegative: on I it is the nonnegative subsolution defect,
and at b it includes the atom G(b)delta_b. There is no atom at a because
G(a)=0. For a smooth compact truncation the interior defect is integrable;
one can also check its total mass by testing the equation with increasing
phase cutoffs. Since integral LG=M integral G-integral G dmu, its total
mass including the endpoint atom is at most integral H0+M integral G.
In particular nu is a finite positive measure. This is only a finiteness
claim; an L2 density for nu is neither needed nor asserted.

Put, with zero extensions of the ordinary source terms,

    A=LG-Delta_v G+G+H0,
    g=P^(-1)A.

OSD3.1--3.3 and OSD4.1 give

    ||g||_2+||Tg||_(L2_(t,x)H_v^(-2))<=C_M||H0||_2.     (OSD5.1)

The equality PG=A-nu and the causal inverse give

    g-G=P^(-1)nu>=0.                                 (OSD5.2)

Thus g is a nonnegative envelope of G even though the derivative source
A is signed. Positivity is used only for the separate defect nu. One can
verify the inversion first by Duhamel for the compact classical G and its
endpoint atom, then approximate nu by finite smooth positive measures.
Equivalently the explicit Fourier-characteristic causal inverse in OSD4
gives the same distributional identity. This does not discard nu from an
unrestricted Fourier averaging estimate.

## OSD6. Full spacetime averaging needs only an L2 envelope

Suppose 0<=f<=g on all time-space-velocity, f in L2_(t,x)H_v^s,
g in L2, and Tg in L2_(t,x)H_v^(-2). Then for every fixed finite R,

    ||f||_(Lp(R_t x R_x^d x B_R))
       <=C_R[||f||_(L2 H_v^s)+||g||_2+||Tg||_(L2 H_v^(-2))]
                                                               (OSD6.1)

for some p>2 depending only on d,s. No L-infinity_tL2 hypothesis on g is
needed in this whole-time formulation.

Here are the changed averaging details. For a compact smooth velocity
test phi, Fourier transform also in t and write omega=(tau^2+|xi|^2)^(1/2).
At omega>=1 take A=omega^(2/3) in the resolvent identity. If
|tau|<=C_R|xi|, the DDR4 estimates apply and give omega^(-1/6) for both
the g term and the H_v^(-2) source term. If |tau|>C_R|xi|, with C_R chosen
larger than twice the velocity support radius, then
|tau+v dot xi|>=c_R omega on that support. Direct differentiation through
order two bounds the source resolvent by C_phi omega^(-1); the g term is
at most C_phi A/omega=C_phi omega^(-1/3). Therefore

    ||integral phi(v)g(t,x,v)dv||_(H_(t,x)^(1/6))
       <=C_phi[||g||_2+||Tg||_(L2 H_v^(-2))].            (OSD6.2)

The low Fourier frequencies cost ||g||_2. Apply this to the velocity
mollifier centered in B_(R+2). With beta=1/6 and m=d+2, multiplication
by a fixed velocity cutoff and velocity smoothing give

    ||chi S_epsilon g||_(H_(t,x,v)^beta)
       <=C epsilon^(-m) N,
    N=||f||_(L2 H_v^s)+||g||_2+||Tg||_(L2 H_v^(-2)).

Sobolev embedding in dimension D=1+2d gives an exponent
p0=2D/(D-2beta)>2. The same positive-mollifier and level-set argument as
PEG3, using ||f-S_epsilon f||_2<=C epsilon^s N, gives OSD6.1 for

    2<p<2+2s(p0-2)/(m p0+2s).                          (OSD6.3)

The estimate is homogeneous. In particular no term independent of the
truncation or of its source enters the small-level-set iteration.

## OSD7. Applying the gain to the exact target

Use the normalized BAH local comparison, 0<=u<=1 and source norm at most
one. Choose the nested kinetic cutoffs phi used in its first De Giorgi
iteration, with phi=0 at the initial time of their enclosing cylinder.
Set G_epsilon=beta_epsilon(u+phi-1), where beta_epsilon is smooth convex,
0<=beta_epsilon'<=1, vanishes below epsilon and increases to the positive
part. As in DDR6, this has compact classical phase support, initial value
zero, and

    (T-L)G_epsilon<=H0,
    H0=C delta_cut^(-2)1_(u+phi-1>0).

All preceding estimates are uniform in epsilon. Applying OSD6 to the
envelope in OSD5 and then using Fatou yields

    ||(u+phi-1)_+||_Lp^2<=C_M||H0||_2^2.              (OSD7.1)

This supplies the same homogeneous local Lp input to BAH4's numerical
De Giorgi recurrence. Choosing the cutoffs to vanish at the initial time
is the usual nested-cylinder choice, and does not change their inner set
or their structural derivative bounds. No initial-data term is needed.

BAH5's repaired outgoing barriers and its classical comparison use only
the original stable bounds and increment evenness. Its propagation,
covering and oscillation argument, including the corrected long barrier
horizon, therefore applies. Under kinetic rescaling D_r=r^sigma D, so an
upper bound M is preserved under contractions; the bounded expansions
cost only the fixed geometric factor recorded in BDH4. Compact-cylinder
localization and Euclidean Holder conversion are the audited BAH7 steps.

This proves the conclusion in OSD1 within its additional global-extension
and one-sided-defect hypothesis. It makes no estimate of the positive
transpose defect for an unrestricted radial kernel, and it does not change
the unresolved status of the exact full-class problem.
