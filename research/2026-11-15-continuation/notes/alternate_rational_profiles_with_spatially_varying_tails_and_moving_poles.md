# Fixed rational velocity degree is closed without a constant tail value

Date: 2026-11-15 UTC.
Authors: `/root/independent_route` and `/root/lag_flux`.
Abbreviation: **RTA**, version 1.
Status: complete proper-class candidate; independent audit requested.
The exterior elimination and spatial-mollification idea were supplied
by `/root/lag_flux`; `/root/independent_route` checked them, completed
the derivative interpolation, and extended the argument to moving poles.
These are collaborative derivations, not an independent audit.

## 1. Precise scope and conclusions

Work in d=1 with the FULL original even stable-comparable kernel:

    f_t+v f_x=L_q f+h,
    L_q f=int q(t,x,v,w)D_w f nu_sigma(dw),
    lambda<=q<=Lambda, q(w)=q(-w), 0<sigma<2.

The equation is imposed only on the target cylinder
(0,1] times (-1,1)_x times (-1,1)_v. The bounded classical function
retains all its receiving values for v in R. Let M be its full target
solution bound, H the bounded-source norm, and F=M+H.

Suppose, for one FIXED angular degree m>=1,

    f(t,x,v)=sum_(k=-m)^m p_k(t,x)z_(a(t))(v)^k,
    z_a(v)=(v-i a)/(v+i a),                         (RTA1)

is real. Here a(t)>0 is C1 on [0,1]; the p_k are C1 in time and finite
trigonometric polynomials in x with a common period ell<=1. Let omega
be the maximal physical spatial frequency and set

    a_*=max_t a(t)<=1,
    omega a_*^(1+sigma)<=C_0.                     (RTA2)

There is now NO restriction on the spatial dependence of the limit

    A(t,x)=lim_(|v|->infinity) f(t,x,v)=sum_k p_k(t,x).

The degree m is fixed across the family. Spatial mode count and time
piece count are arbitrary. There is no uniform bound on a', no uniform
positive lower bound on a, and no bound on max a/min a.

Put

    beta=min{sigma,(1+sigma)/2}.

For a FIXED pole a(t)=a, the exact interior Euclidean estimate holds
with the explicit exponent

    alpha_fixed=beta/(1+sigma)
               =min{sigma/(1+sigma),1/2}.          (RTA3)

For an arbitrary moving pole, let alpha_par>0 be a structural
Euclidean exponent from the ordinary velocity-parabolic consequence
of XIH. Then the estimate holds with

    alpha_moving=min{beta/(1+sigma),
                     alpha_par beta/sigma}>0.     (RTA4)

The constants depend on sigma,lambda,Lambda,m,C_0 and the fixed
interior geometry, not on a(t), its derivative, or the coefficient
derivatives. The angular degree is NOT allowed to grow in this note.
The unrestricted target remains open.

## 2. Exact inputs and full-tail preliminary bounds

RVC v2 is
`alternate_rational_velocity_profiles_with_a_shrinking_pole_have_uniform_holder_control.md`,
blob `ac8f709bc8d8a68197713278c791d060859fb3b1`.
RMP v1 is
`alternate_moving_rational_poles_reduce_to_uniform_parabolic_velocity_control.md`,
blob `62f4b733dac915989f2589fe1b71aac48fe18b7a`.
Only their elementary angular, tail, and interpolation ingredients are
used before the explicitly stated parabolic application below. Their
constant-tail amplitude theorem is NOT assumed for RTA.

For the moving-pole conclusion, XIH and its complete independent audit
were reopened in full:

- `../../2026-10-28-continuation/position_independent_exact_holder.md`,
  blob `94d5aba1342b871016686e06c4137afea11b685e`;
- `../../2026-10-28-continuation/position_independent_exact_holder_counter_audit.md`,
  blob `c7f67091f5850bac927673bf26b7548d2c4cdea8`.

XIH proves the exact classical Euclidean estimate for arbitrary Borel
q(t,v,w) independent of position, all stable orders, and the complete
tails, using its recorded audited reduction/NDF inputs. A function made
constant in a dummy position variable gives its ordinary parabolic
consequence. No position independence is imposed on the original q here.

All constants below may depend on fixed m. First take a_* sufficiently
small. For each time, a bounded angular polynomial satisfies

    |f(t,x,v)-A(t,x)|<=C_m M min(1,a(t)/|v|),
    int |D_w f|nu_sigma(dw)<=C_m a(t)^(-sigma)M.   (RTA5)

The full-tail integral is obtained by splitting the estimate, not by
deleting any marks. The exact identity

    partial_a z_a^k=(k/(2a))(z_a^(k+1)-z_a^(k-1))

shows that the PHYSICAL f_t, expressed in the instantaneous angular
coordinate, has degree at most m+1, including every a' contribution.
An angular grid with a uniform reconstruction factor has real nodes
|v_j|<=C_m a(t)<1. At these nodes, the elementary bound
|v_j f_x|<=C_m a(t)omega M is enough; no constant tail is required.
Reconstructing f_t from the PDE gives

    ||f_t(t)||_(all x,v)
       <=C_m[a(t)omega+a(t)^(-sigma)]M+C_m H
       <=C_m a(t)^(-sigma)F.                     (RTA6)

The last step uses omega a(t)^(1+sigma)<=C_0, which follows from RTA2.
Also ||f_x||<=omega M by spatial Bernstein.

For every v_j in [1/2,3/4] and either sign, the full exterior collision
bound is

    |L_q f(t,x,plus-or-minus v_j)|
          <=C_m M a(t)log(e/a(t)).                (RTA7)

Subtract A(t,x) only in the velocity integral at this fixed x. The small
marks use exterior second derivatives O_m(a M), receiving velocities
near zero contribute int min(1,a/|y|)dy, and the further tail is O_m(a M).
Thus RTA7 does not need A to be independent of x.

As throughout RVC/RMP, continuous extremal inequalities for the explicit
profile extend a.e. equation/source bounds to the chosen physical nodes.
No exceptional value of a measurable h is evaluated without this step.

## 3. Two exterior equations bound A_x and expose a bounded flux

At each time write u=a(t)/v and

    f(t,x,v)=A(t,x)+u B(t,x)+u^2 C(t,x)+...,
    |B(t,x)|<=C_m M.                              (RTA8)

This is the ordinary Taylor expansion near u=0 of the finite rational
profile. Every fixed-order u derivative is bounded by C_m times its
angular sup norm. In particular it applies separately to f_t, whose
degree is at most m+1, and to f_x. It is unnecessary to differentiate
RTA8 in time or estimate a'.

Let T(v)=f_t(t,x,v)+v f_x(t,x,v). For any fixed exterior v_j, the
antisymmetric combination expands as

    [T(v_j)-T(-v_j)]/(2v_j)
      =A_x+[a U+a^2 W]/v_j^2
         +O_m(a^3||f_t||+a^4||f_x||),             (RTA9)

where U is the first u coefficient of the PHYSICAL f_t and W the
second u coefficient of f_x. These coefficients are common to the two
test velocities. Choose two distinct v_1,v_2 in [1/2,3/4] and fixed real
weights w_1,w_2 such that

    w_1+w_2=1,       w_1/v_1^2+w_2/v_2^2=0.

Both unknown leading terms in RTA9 cancel. The left side is bounded by
C_m F using the actual exterior PDE and RTA7. The remaining error is
at most C_m[a^(3-sigma)+a^(3-sigma)]F by RTA6 and RTA2. Hence

    ||A_x||_infinity<=C_m F.                     (RTA10)

The symmetric exterior combination at either test velocity gives

    [T(v_j)+T(-v_j)]/2
       =A_t+a B_x+O_m(a^2||f_t||+a^3||f_x||).

The error is O_m(a^(2-sigma)F), uniformly bounded because sigma<2.
Define the continuous remainder R=A_t+a B_x. We have the EXACT identity

    A_t+partial_x[a(t)B]=R,
    ||R||_infinity<=C_m F,   ||B||<=C_m M.        (RTA11)

Pole motion does not create an extra term in this spatial divergence.
RTA11 is a bounded-flux equation for the actual tail coefficient, not a
claimed bound on A_t itself.

## 4. Spatial mollification and relative-amplitude damping

Let A_l=A*rho_l be a real nonnegative smooth spatial mollification of
the periodic extension, at a constant radius l>0. RTA10--11 give

    ||A-A_l||<=C l F,      ||(A_l)_x||<=C F,
    ||(A_l)_t||<=C(1+a_*/l)F.                    (RTA12)

These estimates use convolution on the full periodic extension, so
there is no boundary loss when l exceeds the spatial period.

Define D_l(t)=||f(t)-A_l(t)|| over a complete spatial period and all v.
If D_l exceeds a fixed large multiple of l F, then

    ||f-A||<=D_l+C l F

and the angular tail estimate applied with THIS relative norm shows
that every active extremum of f-A_l lies in |v|<=C_m a(t). Outside a
larger C_m a(t) interval, |f-A_l|<=D_l/2. More explicitly, first require
D_l>=8||A-A_l||, then choose the fixed tail radius so that the decaying
part contributes at most D_l/4. All active extrema lie inside the
physical PDE domain when a_* is sufficiently small.

At an active positive maximum, f_x=(A_l)_x, and every centered velocity
increment of f-A_l is nonpositive. The complete lower-row tail above
a fixed multiple of a(t) consequently gives damping
-c_m a(t)^(-sigma)D_l. The transport contribution at that extremum is
bounded by C_m a(t)F, and RTA12 bounds the subtracted time derivative.
The same argument applies to a negative extremum. Thus, above the
threshold C l F,

    D_l'<=-c_m a_*^(-sigma)D_l+C_m(1+a_*/l)F.     (RTA13)

The standard scalar barrier for this threshold inequality yields,
for t>=1/4,

    D_l(t)<=C_m[l+a_*^sigma+a_*^(sigma+1)/l]F.     (RTA14)

Indeed the barrier is chosen above the threshold, and the initial
excess decays as exp[-c_m t/a_*^sigma]; it is absorbed by the displayed
a_*^sigma term. The norm is locally Lipschitz for each individual
positive C1 pole, so the a.e. maximum argument suffices.

Choose l=a_*^((1+sigma)/2). Adding ||A-A_l|| gives

    E(t):=||f(t)-A(t)||<=C_m a_*^beta F,
    beta=min{sigma,(1+sigma)/2},     t>=1/4.      (RTA15)

This is again a maximal-pole estimate, not an unjustified instantaneous
estimate for a rapidly moving pole.

The bounded-flux equation also gives a uniform temporal modulus for A.
For a time increment delta<=1, mollify instead at l=sqrt(delta) in
RTA12. Then

    |A(t,x)-A(t',x)|<=C_m F sqrt(|t-t'|).          (RTA16)

Together with RTA10, A is uniformly spatial-Lipschitz and Euclidean
time-1/2 Holder.

## 5. Explicit fixed-pole exponent

First let a(t)=a. Set g=f-A. Its spatial frequency is at most omega,
its angular degree at most m, and its angular value at infinity is zero.
RTA15 and Bernstein therefore give, on the later time strip,

    ||g||<=C a^beta F,
    ||g_x||<=omega||g||<=C a^(beta-1-sigma)F,
    ||g_v||<=C_m a^(-1)||g||<=C a^(beta-1)F.      (RTA17)

The coefficient B in RTA8 is a linear angular derivative of g at
infinity, so the stronger relative estimate ||B||<=C_m E holds.
It follows from RTA11 and spatial Bernstein that

    ||A_t||<=C F+C_m a omega E.

On |v|<1, split v f_x=v A_x+v g_x. The first term is bounded by RTA10;
the second satisfies ||v g_x||<=C_m a omega E by its angular tail.
The full stable collision is bounded by C_m a^(-sigma)E. The actual
PDE then gives

    ||f_t||+||A_t||+||g_t||
                 <=C[1+a^(beta-sigma)]F.         (RTA18)

Thus the largest conservative interior slope of g is
C a^[-(1+sigma-beta)]F. Interpolating it with amplitude a^beta yields

    |g(z)-g(z')|<=C F |z-z'|^[beta/(1+sigma)].     (RTA19)

The straight segment remains in the target interior. Since
beta/(1+sigma)<=1/2, RTA10 and RTA16 give the same exponent for A.
This proves the fixed-pole conclusion RTA3 without any external
parabolic regularity input.

## 6. Arbitrary moving poles via the actual parabolic slices

For moving a, still ||B||<=C_m E and ||B_x||<=C_m omega E. RTA11 and
the same transport split on |v|<1 yield, using a(t)<=a_*,

    ||A_t||+||v f_x||<=C F+C_m a_* omega E
                       <=C a_*^(-gamma)F,
    gamma=sigma-beta>=0.                         (RTA20)

Although A already has the uniform time modulus RTA16, the possibly
larger derivative bound RTA20 is what pays the actual slice source.
For a fixed original x, the SAME g satisfies

    g_t=L_(q(t,x,v,w))g+[h-v f_x-A_t].

The source on t>=1/4, |v|<1 is bounded by C a_*^(-gamma)F, while
all receiving velocities have the bound C a_*^beta F from RTA15.
Make this function independent of a dummy spatial variable and apply
the precise XIH parabolic consequence. Fixed local rescalings and a
finite cover give, on the target interior and at the same original x,

    |g(t,x,v)-g(t',x,v')|
      <=C a_*^(-gamma)F (|t-t'|+|v-v'|)^alpha_par. (RTA21)

XIH's exponent is already Euclidean in time and velocity, so no
intrinsic time conversion is hidden. If the equation is specified
almost everywhere, Fubini gives the fixed-x application for almost
every original x; classical continuity and the uniform bound extend
it to every x.

Interpolation with RTA15 gives exponent
alpha_par beta/(beta+gamma)=alpha_par beta/sigma. Spatial interpolation
of E with omega E gives exponent beta/(1+sigma). Finally add the
spatial-Lipschitz/time-1/2 function A. This proves RTA4.

For the previously excluded regime a_* bounded below by the small
threshold, omega is uniformly bounded by RTA2, since m is fixed.
Then f_x is uniformly bounded and the original fixed-x equation for f
has bounded parabolic source h-v f_x on |v|<1. XIH gives the same
positive t,v control, and x control is Lipschitz. If the pole is fixed,
all angular derivatives and omega are bounded directly, and the PDE
gives a full interior Lipschitz bound, as needed for RTA3. No lower
bound on the CURRENT pole is used in the moving-pole case.

## 7. Consequence for the proposed inverse architecture

The fixed-angular-degree rational architecture proposed in this run
cannot evade a uniform positive exponent by removing its tail
cancellations or moving its pole rapidly. The proof uses the original
row and complete tails, not a surrogate law or a coefficient gluing.
For moving poles the only imported theorem is applied after the actual
transport source has been paid on each original fixed-x slice.

This completes the natural fixed-degree rational family considered here.
Unbounded angular degree, a failure of the frequency/maximal-pole
relation, or a different velocity basis are outside the statement. The
next general research action returns to dense-spectrum all-order
occupation estimates; no claim about those remaining architectures
follows from this note.
