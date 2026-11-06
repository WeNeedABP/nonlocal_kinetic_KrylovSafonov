# Brownian overlap from a time-integrated receiver seed

Date: 2026-11-05. Author: `/root`. Abbreviation: BTA.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This strengthens the deterministic time/center proper class of BCO.
It does not permit the profile to depend on the evolving position.
The original unrestricted Holder target is not resolved.

## 1. The strengthened receiver hypothesis

Fix `d>=1`, `T,b>0`, `X,C_in>=0`, and `J>0`. Set

    V=2(X+J)/T,  delta=min(1,V/4),
    R>=max(1,2V+delta).

For almost every t let `psi_t:R^d->[0,infinity]` be lower
semicontinuous, jointly Borel in `(t,v)`, and suppose only

    int_0^T int_(B_R) psi_t(v)dvdt<=B<infinity.             (BTA1)

There is no pointwise-in-time upper bound on the receiver integral.
Let g(t,c) be a measurable selection of the minimizers of

    psi_t(v)+b|v-c|^2.

For deterministic `|x|<=X`, `|c|<=C_in`, and standard d-dimensional
Brownian motion W, define the genuine selected path endpoint

    Y_T=x+int_0^T g(t,c+W_t)dt.                           (BTA2)

For any two profiles satisfying the same data, the endpoint laws
have a common absolutely continuous component of mass at least
a positive constant depending only on these data. Singular parts
are allowed. The conclusion holds in every d and has no restriction
on a stable order: no stable generator is being replaced by Brownian
motion here. These are the Brownian CENTER laws of the stated class.

The frozen input is BCO,
`root_multidimensional_brownian_monotone_overlap.md`, blob
`3a7e91271b5c92a6f9431ec11296ea02eb455242`, especially Sections 2--4.
Its independent audit is
`../audits/kjn_audit_multidimensional_brownian_monotone_overlap.md`,
blob `b3823ad981e8015fcc288b9f15d5638fb0b01ec2`.
BCO supplies uniform Sobolev moments when the center gradient is
bounded at every time. The proof below truncates TIMES of large
gradient and pays their convex Monge--Ampere increment.

## 2. A global convex increment estimate

For a finite convex function F on R^d, write

    MA_F(E)=|partial F(E)|

for its Alexandrov Monge--Ampere measure. We use its weak continuity
under local uniform convex convergence and the usual smooth formula.
Primary statement checks: De Philippis--Figalli,
[Section 2.1, equation (2.2) and Proposition 2.4](https://people.math.ethz.ch/~afigalli/lecture-notes-pdf/The-Monge-Ampere-equation-and-its-link-to-optimal-transportation.pdf);
Colesanti--Ludwig--Mussnig,
[Theorems 4.2--4.3 and equation (1.1)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9276625/).
These statements were opened and inspected on 5 November. Only the
measure definition, weak continuity, positive polarization, and
classical parallel-body formula are imported; the bound below is
derived here.

If F is globally L-Lipschitz and H is convex and globally
eta-Lipschitz, then

    MA_(F+H)-MA_F is a nonnegative finite measure,
    [MA_(F+H)-MA_F](R^d)
                       <=C_d eta(L+eta)^(d-1).           (BTA3)

For positivity, convolve F and H with the same positive smooth
approximate identity. Their Hessians are positive semidefinite, so
`det(D^2F+D^2H)>=det D^2F` pointwise. Local uniform convergence and
weak continuity of MA pass this inequality to the original functions.

Here is the total-mass argument, including the relevant behavior at
infinity. Put `K_F=closure(dom F*)`, a compact convex set contained in
B_L. Every subgradient of F belongs to K_F. Conversely, every
interior point p of dom F* is a subgradient somewhere: choose a small
dual ball about p on which F* is bounded above; Fenchel's inequality
then makes `F(x)-p dot x` coercive, so it attains its minimum.
The convex boundary is Lebesgue null; if K_F is lower dimensional,
both its volume and the subgradient-image volume are zero. Hence

    MA_F(R^d)=|K_F|.                                     (BTA4)

The recession function of F is the support function of K_F. Addition
of recession functions therefore gives

    K_(F+H)=K_F+K_H,

where the right side is the compact Minkowski sum. Closures are
essential here; no assertion about an unclosed dual domain is needed.
Since `K_H subset B_eta`, the total increment in BTA3 is at most

    |K_F+B_eta|-|K_F|<=C_d eta(L+eta)^(d-1).

The last inequality is the parallel-body bound for a convex set
inside B_L. For example it follows by integrating surface area of
its outer parallel sets; Cauchy's projection formula bounds each such
surface area by that of the containing ball. Equivalently use the
classical Steiner formula and monotonicity of intrinsic volumes.
The argument also covers a lower-dimensional K_F.

## 3. Brownian convex averaging with an L2 time envelope

Temporarily consider arbitrary deterministic finite convex F_t with
time-dependent Lipschitz bound G(t), where

    int_0^T G(t)^2dt<=L_2^2.                             (BTA5)

Use any `0<a<T` and BCO's Gaussian decomposition

    h_t=min(t/a,1), Z=W_a, R_t=W_t-h_t Z.

Z is independent of R and has law `N(0,a I)`. Define Psi_R as in BCO8,
including its linear term x dot z. Its center gradient A_R is the
conditional endpoint map at almost every z. It is well-defined
because `int G<=sqrt(T)L_2`.

Let Psi_(R,N) keep only times `G(t)<=N` in this integral (and retain
the linear term exactly once). The omitted potential H_(R,N) is convex,
normalized to vanish at zero, and Lipschitz with constant

    eta_N=int_(G>N)G(t)dt<=L_2^2/N.                      (BTA6)

BCO applies to every partial potential. Its gradient A_(R,N) is
continuous and in every finite local W^(1,p). For N increasing along
integers these gradients converge uniformly, since the difference is
bounded by the integral of G on the omitted times. Thus the full
Psi_R is C1 with continuous gradient A_R, and it is the actual
conditional endpoint map at Gaussian-almost every z.

The partial MA measures increase: their differences come from adding
convex time pieces. By local uniform convergence their increasing
limit is MA_(Psi_R). Each partial measure is absolutely continuous,
so the full one is too. Write its density f_R and the partial density
f_(R,N). In particular A_R has the Lusin N property, directly from

    |A_R(E)|=MA_(Psi_R)(E)=0 for every null set E.          (BTA7)

Applying BTA3 with

    L_0=X+sqrt(T)L_2

also gives the stronger, quantitative positive decomposition

    f_R=f_(R,N)+r_(R,N),   r_(R,N)>=0,
    int_Rd r_(R,N)<=epsilon_N,
    epsilon_N=C_d eta_N(L_0+eta_N)^(d-1) ->0.             (BTA8)

The bound is deterministic, uniform over residual paths and profiles.
This is a total-variation bound for a POSITIVE convex increment;
ordinary weak convergence of arbitrary densities would not give it.

BCO13 at exponent `2d` yields

    E int_(B_Z*) f_(R,N)^2
       <=E int_(B_Z*) ||D A_(R,N)||_op^(2d)
       <=C_d N^(2d) T^d |B_Z*|=:B_N.                    (BTA9)

Thus the random full MA densities have a uniform integrability
estimate on every fixed center ball. This remains a theorem about
the Gaussian-parameter map, not a density claim for the original
stable kinetic phase law.

## 4. Quantitative density transfer from the parameter map

Suppose the continuous maps above obey

    B_J subset A_R(B_Z*) whenever sup|R|<=M,
    P(sup|R|<=M)>=3/4,                                  (BTA10)

with fixed M,Z_*. Section 5 will verify this from BTA1.
Let `v_J=|B_J|`. Choose one finite N so that
`epsilon_N<=v_J/32`, and set

    L_N=8B_N,   K_*=64 L_N/v_J,
    E_N={sup|R|<=M, int_(B_Z*) f_(R,N)^2<=L_N}.

By Markov's inequality `P(E_N)>=5/8>=1/2`. On E_N the elementary
inequality for nonnegative f=f_N+r gives

    int_(B_Z* intersect {f_R>K_*}) f_R
       <=(4/K_*) int_(B_Z*) f_(R,N)^2+2 int r_(R,N)
       <=v_J/8.                                        (BTA11)

For instance split where f_N exceeds K_*/2; on the complementary
part of `{f>K_*}`, f is at most 2r. The image under A_R of this
bad input set has volume exactly its MA measure, hence at most v_J/8.

Put

    m_*=(2 pi a)^(-d/2)exp[-Z_*^2/(2a)]>0.

On the remaining target set in B_J, the conditional Gaussian
pushforward has density at least `m_*/K_*`. This can be proved
without assuming injectivity or invoking a full-map Sobolev area
formula: if D is a measurable subset of that good image, let

    E={z in B_Z*: f_R(z)<=K_*, A_R(z) in D}.

Then `A_R(E)=D` up to null sets, and

    |D|=MA_(Psi_R)(E)=int_E f_R<=K_*|E|.

The Gaussian source gives mass at least `m_*|E|`, proving the
claimed lower measure bound. Images are understood in the Lebesgue
completion, or through analytic measurable images of Borel sets.

For two profiles average their conditional bounds. Their separate
good events each have probability at least 1/2, and each conditional
bad image has volume at most v_J/8. Exactly as in BCO18, the endpoint
densities p_i consequently satisfy

    int min(p_0,p_1)dy>=m_* v_J/(4K_*)>0.                 (BTA12)

The original endpoint laws may have additional singular mass, which
does not weaken this common absolutely continuous component.

## 5. Time-integrated proximal receivers give image coverage

Return to BTA1 and put

    K(t)=int_(B_R)psi_t(v)dv,   omega_d=|B_1|,
    K_0(t)=(K(t)+1)/omega_d,
    M=8 sqrt(dT),   Q=C_in+M.

Null exceptional times may be redefined. There is a velocity
`w_0 in B_1` of height at most K_0(t). Minimality gives, as in BCO,

    |g(t,c)|<=2|c|+1+sqrt(K_0(t)/b).                     (BTA13)

In addition, for `c=q+hZ_*e`, `|q|<=Q`, `0<=h<=1`, every active
velocity has the useful LOWER directional bound

    g(t,c) dot e>=-H(t),
    H(t)=2Q+1+sqrt(K_0(t)/b).                            (BTA14)

Indeed `v dot e>=c dot e-|v-c|`, while minimality gives
`|v-c|<=|c|+1+sqrt(K_0/b)` and `c dot e-|c|>=-2Q`.
This bound is independent of the large steering radius Z_*.
It also holds for all convex combinations of active velocities.

Set

    H_2^2=2T(2Q+1)^2+2(B+T)/(b omega_d),
    epsilon=min(T/4, [TV/(4H_2)]^2),
    a=epsilon/2,   K_bar=1+2B/epsilon.                   (BTA15)

Thus `int H^2<=H_2^2`. The bad time set

    D_bad=[0,a] union {t: K(t)>K_bar}

has measure at most epsilon. Its directional cost is at most
`int_(D_bad) H<=H_2 sqrt(epsilon)<=TV/4`.

At every other time, each ball `B_delta(2V e)` has a competitor
of height at most `(K_bar+1)/|B_delta|`. Choose Z_* by BCO20 with
this receiver cap and Q. All active velocities at `q+Z_*e`,
`|q|<=Q`, then have e-component at least V. The radius is fixed
AFTER the good-time threshold K_bar; no circular estimate uses
the larger radial bound in place of BTA14.

Let

    C_bar=Q+Z_*+2,
    G(t)=2C_bar+1+sqrt(K_0(t)/b),
    L_2^2=2T(2C_bar+1)^2+2(B+T)/(b omega_d).              (BTA16)

The convex potential F_t defined by BCO19 has all subgradients
bounded by G(t) on B_(C_bar). Replace it by

    F_t^ext(z)=inf_y [F_t(y)+G(t)|z-y|].                  (BTA17)

BCO's supporting-plane argument shows that this finite convex
G(t)-Lipschitz function agrees with F_t on the whole ball. This
extension is jointly Borel and satisfies BTA5 with the displayed
L_2. Every center used when `sup|R|<=M`, `|z|<=Z_*` lies in the
interior of the agreement ball. The original selected endpoint and
the extended one therefore coincide on the Gaussian source mass
used for the lower bound, in ordinary time almost surely.

For a residual path with `sup|R|<=M`, the conditional convex
potential from the extension has, on `z=Z_*e`, outward derivative
at least

    -X+V(T-epsilon)-int_(D_bad) H
       >=-X+3TV/4-TV/4
       =-X+TV/2=J.                                     (BTA18)

It is C1 by Section 3. Dominated differentiation of directional
quotients is justified by the integrable envelope G(t). Minimizing
`Psi_R(z)-y dot z` on B_(Z_*) for `|y|<J` then forces an interior
minimum, exactly as in BCO. Thus it attains every y in B_J.

Finally `sup|R|<=2 sup|W|` and Doob give
`P(sup|R|>M)<=16dT/M^2=1/4`. This proves BTA10, and BTA12 proves
the asserted uniform common component of the ORIGINAL selector laws.

## 6. What is improved, and what is still missing

The receiver premise is now exactly a finite time integral, rather
than a pointwise cap. The proof retains bad times and pays them with
BTA14; it does not condition them away or erase physical transport.
The dimension-independent heat-potential exponent one half and the
positive convex MA increment are the two mechanisms behind the result.

In the native minimum notation, a spatially independent receiver
profile has `K(t)<=C_R g_min(t)`, so the full minimum-defect budget
does give BTA1 for that proper class. For an evolving spatial profile,
the available receiving seed is attached to its actual selected
position or minimum fiber. Its dependence on the Gaussian path
breaks the deterministic time-kernel conditioning in BCO11.

Thus time intermittency of the receiver seed is no longer an extra
obstruction in the deterministic center class. Controlling physical
position feedback with the original source remains essential; no
such control is proved by BTA.
