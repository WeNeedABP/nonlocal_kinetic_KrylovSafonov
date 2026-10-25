# Local transport-compatible entropies and a full-stable collision obstruction

Date: 2026-10-25. Author: /root/signed_transport/entropy_algebra.
Status: complete auxiliary proofs, author checked; separate review requested.
These are obstructions to two coefficient-independent **instantaneous**
entropy shortcuts. They do not refute the signed time-integrated AT_theta,
nonlocal interaction methods, or the requested Holder estimate.

APC's local posterior-coherence functional has the desired collision source
but unpaid physical transport. The question here is whether changing the
local entropy can remove that transport cost without losing collision control.

## LTC1. Classification for finitely many transport velocities

Let N>=2, let v_1,...,v_N be distinct real numbers, and let
eta belong to C^2((0,infinity)^N). For smooth strictly positive periodic
profiles f_i on a spatial circle, put

    T_eta(f)=-integral sum_i v_i eta_i(f(x)) f_i'(x) dx.

The following are equivalent:

1. T_eta(f)=0 for every such profile.
2. T_eta(f)>=0 for every such profile.
3. T_eta(f)<=0 for every such profile.
4. eta_ij=0 for every i!=j.
5. eta(z)=constant+sum_i phi_i(z_i).

The same result holds on any product of open intervals. For repeated speeds,
eta may instead be an arbitrary function within each equal-speed block,
summed over distinct blocks.

**Proof.** Replacing f(x) by f(-x) reverses T_eta. Thus either all-data sign
implies the zero identity. Define the C^1 one-form

    omega=sum_i v_i eta_i(z) dz_i.

The zero identity says its integral around every smooth closed curve
vanishes. Apply this to smooth approximations of small rectangles in the
(z_i,z_j) plane. The coefficient of dz_i wedge dz_j in d omega is
(v_j-v_i)eta_ij. Divide by the rectangle area and shrink to obtain condition
4. Vanishing mixed derivatives means eta_i depends only on z_i, which gives
5 by integration. Conversely, v_i phi_i'(f_i)f_i' is a spatial derivative.
The block version follows from the identical argument. QED.

This is an all-profile statement. It does not assert that arbitrary
positive-age profiles are reachable under the actual laws used in APC.

## LTC2. Homogeneity and finite moment corrections

If eta is degree-one homogeneous, any equivalent condition in LTC1 forces

    eta(z)=sum_i c_i z_i.

Indeed differentiating Euler's identity sum_j z_j eta_j=eta with respect to
z_i, then using the vanishing mixed Hessian entries, gives z_i eta_ii=0.
The entire Hessian vanishes and homogeneity removes the constant.

Consequently a nontrivial bounded posterior functional

    eta(z)=m H(z_1/m,...,z_N/m),   m=sum_i z_i,

cannot have universally zero or one-sided transport. Linear H gives only
velocity-label moments.

Adding affine combinations of finitely many velocity moments does not change
the Hessian, so cannot repair this obstruction. If one instead adds an
arbitrary C^2 function G of finitely many moments M_k=sum_i a_ki z_i, the
**combined** entropy is still governed by LTC1: a universal transport sign
requires separability, and degree-one homogeneity then requires linearity.
This permits genuine algebraic cancellation but identifies its only possible
homogeneous local endpoint. A conditional logarithmic entropy can be
completed to an unnormalized separable entropy by a mass correction; that
example abandons degree-one homogeneity and is consistent with the theorem.

## LTC3. Every nonzero mixed Hessian creates unbounded signed spikes

If eta_ij(z_*)!=0 for a pair with distinct speeds, there are a compact set K
inside the positive orthant and smooth profiles f^(n) valued in K such that

    T_eta(f^(n))=n A,   A!=0.

Spatial reflection changes A to -A. Every integral of a continuous
zeroth-order function of f^(n), including finite-velocity pressure and moment
expressions, is independent of n.

**Proof.** The coefficient (v_j-v_i)eta_ij has a strict sign on a sufficiently
small rectangle around z_*. A smooth rounded rectangle inside that
neighborhood has nonzero omega integral. Parametrize it by a smooth
2pi-periodic curve gamma. Set f^(n)(x)=gamma(nx). The one-form integral
repeats n times; ordinary change of variables leaves every zeroth-order
integral unchanged. QED.

NTS's explicit three-group spike is therefore an instance of a complete
local classification. No local entropy retaining a nonzero mixed Hessian
can satisfy an all-profile instantaneous upper bound by zeroth-order
pressure or moments. Temporal cancellation remains possible.

## LTC4. Separable scalar entropies lack a universal collision sign

Consider the separable velocity-density entropy

    H_phi(f)=integral_R phi(f(v)) dv.

Fix 0<sigma<2 and 0<lambda<Lambda. Let phi belong to C^3([0,infinity)),
phi(0)=0, and suppose phi''(c)!=0 at some c>0. There exist smooth compactly
supported nonnegative probability densities f_n and smooth coefficients
lambda<=a_n<=Lambda for which

    P_phi(f_n,a_n)=integral phi'(f_n) L_0(a_n f_n) dv > 0,

where

    L_0 u(v)=PV integral [u(v+w)-u(v)]|w|^(-1-sigma) dw.

There are also choices giving strictly negative production. The backward
generator a_n L_0 has the full admissible stable kernel

    K_n(v,v+w)=a_n(v)|w|^(-1-sigma),

which is increment even. Its forward operator is exactly L_0(a_n f).
No velocity graph, jump truncation, or omitted stable tail is used.

The assertion is about the convergent algebraic instantaneous production
at smooth probability data. It does not assert failure of a time-integrated
entropy bound, coefficient-dependent weight, or additional correction term.

### Construction

Choose F>=0 smooth and compactly supported, integral F=1, with F=c on a
nonempty interval I. A plateau of sufficiently short length makes this
possible for any c>0. Choose nonzero chi in C_c^infinity(I), |chi|<=1, and set

    g_n(v)=chi(v)cos(nv),
    a_n(v)=a_0+delta g_n(v),
    f_n^raw(v)=F(v)+epsilon g_n(v),

where lambda<a_0<Lambda, delta>0 lies below both ellipticity margins, and
|epsilon|<c/2. Nonnegativity and coefficient bounds are immediate. Because
F=c on the support of chi,

    a_n f_n^raw
      =a_0 F+(a_0 epsilon+c delta)g_n+epsilon delta g_n^2.  (LTC4.1)

Put

    kappa_sigma=integral (1-cos z)|z|^(-1-sigma) dz>0.

For b in C_c^infinity(R), centered rescaling directly proves

    n^(-sigma)L_0[b(v)exp(inv)]
           +kappa_sigma b(v)exp(inv) ->0 uniformly in v.  (LTC4.2)

Indeed put w=z/n and multiply by exp(-inv). The centered numerator is

    [b(v+z/n)exp(iz)+b(v-z/n)exp(-iz)-2b(v)]/2.

Taylor's formula bounds it by C z^2 for |z|<=1, uniformly in v,n>=1, and
boundedness gives C for |z|>1. Uniform continuity of b and dominated
convergence against min(z^2,1)|z|^(-1-sigma) prove LTC4.2 uniformly in v.
Consequently

    n^(-sigma) integral g_n L_0 g_n
           ->-(kappa_sigma/2)integral chi^2,              (LTC4.3)
    ||L_0 g_n||_infinity+||L_0(g_n^2)||_infinity<=C n^sigma. (LTC4.4)

The factor 1/2 follows from the elementary cos^2 oscillatory average.
The second bound also follows by splitting the centered integral at 1/n.

### Production sign

On I, Taylor's theorem gives

    phi'(f_n^raw)=phi'(F)+epsilon phi''(c)g_n+R_n,
    |R_n|<=C_phi epsilon^2 |g_n|^2,

where R_n is supported in I. Terms pairing the fixed phi'(F) with
L_0 g_n or L_0(g_n^2) are O(1): subtract phi'(0), use self-adjointness of
L_0, and move it onto the fixed compactly supported C^2 function
phi'(F)-phi'(0), whose fractional Laplacian is bounded. Terms containing
the fixed L_0 F are also O(1). Equations LTC4.1--4.4 therefore yield

    P_phi(f_n^raw,a_n)/n^sigma
      =-A_sigma epsilon phi''(c)(a_0 epsilon+c delta)
           +O(epsilon^2(|delta|+|epsilon|))+o_n(1),         (LTC4.5)

with A_sigma=(kappa_sigma/2)integral chi^2>0. Constants are uniform for small
epsilon and a fixed sufficiently small delta.

Take epsilon of sign opposite to phi''(c), then make |epsilon| so small that
|a_0 epsilon|<=c delta/2 and the error is less than half the positive leading
term. This gives positive production for sufficiently large n. Taking
epsilon of the same sign as phi''(c), again sufficiently small, gives
negative production. The leading term is linear in epsilon delta, whereas
the displayed error is quadratic or higher in epsilon.

Normalize f_n=f_n^raw/Z_n, Z_n=integral f_n^raw. Integration by parts gives
Z_n=1+O_M(n^(-M)) for every M. Normalization preserves smoothness,
nonnegativity and support. Taylor's theorem on the common bounded range,
together with LTC4.4, shows that the change of production is o(n^sigma);
both strict signs survive for the probability densities. QED.

The condition lambda<Lambda is essential to this construction. At a single
constant coefficient, convex entropy dissipation holds. The obstruction
says that any nonzero allowed source dependence already defeats a universal
sign for a fixed nonlinear scalar entropy in the stated smooth class.

## Research implication and remaining scope

LTC1--LTC4 rule out a direct instantaneous repair of APC by a
coefficient-independent local entropy of these forms. Bounded degree-one
posterior entropy cannot acquire a universal free-transport sign unless it
becomes linear. Separable nonlinear density entropy removes free transport,
but arbitrary source dependence destroys its universal collision sign.
Affine moment corrections do not change the first obstruction.

AT_theta remains open. A proof can still use signed temporal cancellation,
a nonlocal spatial interaction, a controlled coefficient-dependent weight,
or entropy terms whose adverse production is paid elsewhere. None of those
costs is estimated here. The next useful entropy test must include the actual
compensating interaction or correction, instead of asking for another
all-state pointwise sign.

