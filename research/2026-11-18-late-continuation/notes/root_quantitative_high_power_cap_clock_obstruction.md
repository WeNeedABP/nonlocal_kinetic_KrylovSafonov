# Vanishing power-cap receivers force a divergent fixed-shape scalar clock

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **QHC31**, version 3.
Status: proved method obstruction; independent audit requested.
This is not a counterexample to an actual native history or to the target.

NHP31 left shrinking cap slack open. For the fixed radial super-Gaussian
profile used there, its same exact zero-curvature receiver choice gives
a quantitative lower bound. The clock grows at least linearly in
`(n-1) artanh(eta)`. Consequently even a shrinking slack cannot keep
this separately minimized clock bounded while the literal powered cap
receiver tends to zero. Section 4 makes the constants uniform even over covariance shapes depending
on n. Section 5 gives a qualitative version for every fixed smooth convex
radial profile. An unboundedly changing radial exponent or a nonradial
profile is not addressed.

## 1. Exact scalar method and hypotheses

The source is NHP31 v1,
`native_fixed_profile_high_power_clock_obstruction.md`, Git blob
`84d21297422aea14c95130d3bc3b3b9f8bd3bbb9`, independently checked in
`root_audit_fixed_profile_high_power_clock.md`, blob
`8b9c7cf9bcea32d980e456cd0e337ba10931e51d`.
Its actual native premise comes from NFC31, but the obstruction below
concerns the scalar infimum, not simultaneous realization by a field.

Fix `p>2`, a full-column-rank mark matrix B, and

    phi(U)=(1+|U|^2)^(p/2),
    R_+(U,w)=exp(phi(U)-phi(U-Bw)),
    R_-(U,w)=exp(phi(U)-phi(U+Bw)).

For every integer `n>=2` and `0<eta<1`, let

    tau_(n,eta)(U,w)
      =inf { q[R_+ x^n+R_- y^n-2-n(x+y-2)]
                    +q_0 n|x+y-2| :
                   q_0<=q<=q_1, 0<=x,y<=1+eta },
    I_(n,eta)(U)=integral tau_(n,eta)(U,w)|w|^(-d-sigma)dw,
                                                               (QHC1)

where `0<sigma<2` and `0<q_0<=q_1` are fixed. At fixed n,eta,U the
integral is well defined: its negative part is `O(|w|^2)` near zero
and bounded at infinity, by NHP's checked scalar estimate. Only its
nonpositive sign at selected outputs is needed below.

Let the fixed covariance shape have symmetric dilation matrix A with
one positive eigenvalue `a_+>0`, and determinant dilation Q. Thus its
shape term is

    S(U)=-Q+(p/2)(1+|U|^2)^(p/2-1) U^T A U.             (QHC2)

The NSG/NHP covariance has this form and `tr A=2Q>0`. A sourcewise
scalar clock is a number gamma for which, with any chosen `c>=0`,

               c I_(n,eta)(U)-S(U)>=-gamma  for every U. (QHC3)

Both c and eta may depend on n. The matrix A and profile exponent p
remain fixed. An overall covariance rescaling changes only the positive
amplitude after the stable mark change of variables, and is allowed.

## 2. Uniform gain-set bound and an explicit output

Put

    b=phi(U+Bw)+phi(U-Bw)-2phi(U)>=0,
    xi=[phi(U+Bw)-phi(U-Bw)]/2,
    G_U={w:max(R_+,R_-)>1}.

For w in G_U, radial monotonicity implies either
`|U-Bw|<|U|` or `|U+Bw|<|U|`. In particular `|Bw|<2|U|`,
and both receiving radii are at most `3|U|`. Since phi is positive,

    M_U:=sup_(G_U)|xi|
        <=(1/2)(1+9|U|^2)^(p/2)
        <=C_p(1+|U|^2)^(p/2),   C_p=3^p/2.             (QHC4)

At U=0 the gain set is empty; the same bound is harmless. Define

                       N=(n-1) artanh(eta).              (QHC5)

Whenever `C_p(1+|U|^2)^(p/2)<=N`, NHP's EXACT receivers

    x=1-tanh(xi/(n-1)),  y=1+tanh(xi/(n-1))

are feasible throughout G_U. They have `x+y-2=0` and

    R_+ x^n+R_- y^n
       =2 exp(-b/2) cosh(xi/(n-1))^(1-n)<=2.             (QHC6)

Off G_U use x=y=1. The current is nonpositive at every full mark,
so `I_(n,eta)(U)<=0`. This argument uses neither a small-mark
truncation nor an asymptotic approximation to the receiver minimum.

Suppose N>=C_p. Choose a unit eigenvector e of A for a_+ and

    U=r e,    r^2=(N/C_p)^(2/p)-1.

Then QHC4--6 apply, and QHC3 forces the explicit lower bound

    gamma>=-Q+(p a_+/2)
                   [(N/C_p)-(N/C_p)^(1-2/p)].           (QHC7)

In particular there are positive fixed constants c_*,C_* such that

              gamma>=c_* (n-1)artanh(eta)-C_*             (QHC8)

for ALL n>=2 and 0<eta<1. One may take
`c_*=p a_+/(4C_p)` and
`C_*=Q+c_* C_p 2^(p/2)` when Q>0. Indeed for
`N>=C_p 2^(p/2)` the square bracket in QHC7 is at least
`N/(2C_p)`. For smaller N use U=0: its observer ratios are both at
most one, so choosing x=y=1 gives `I_(n,eta)(0)<=0` and hence
`gamma>=S(0)=-Q`. The stated C_* covers that entire range.

The bound is independent of the physical amplitude c. For a changed
mark matrix sB with any s>0, the substitution w'=sw preserves the
gain-set supremum and multiplies I by s^sigma. Thus the same result
holds for every overall observer scale at the fixed shape.

## 3. Shrinking-slack corollary and exact scope

The true cap level in NHP/NSG is `a=(1+eta)^(-1)`. Its powered
receiver factor is `a^n`. Since, for 0<eta<1,

    artanh(eta)>=log(1+eta),    n-1>=n/2,

QHC8 implies

                   gamma>=(c_*/2) log(1/a^n)-C_*.        (QHC9)

Thus for ANY sequence n_k>=2 and 0<eta_k<1, if
`(1+eta_k)^(-n_k)->0`, every compatible separately minimized
fixed-shape scalar clock satisfies `gamma_k->+infinity`.
This includes eta_k->0. In that small-slack case the governing
quantity is n_k eta_k, since artanh(eta_k)/eta_k->1.

This extends NHP's fixed-positive-slack obstruction; it rules out a
bounded ordinary clock for that method even when the cap is tightened
while the power is increased. It does NOT show that a divergent clock
cannot be paid by a new functional or by a different actual-history
argument. In particular it makes no assertion about the signed PES
current, shared receiving ratios across observer outputs, shapes A or
unboundedly changing radial profiles, or a full classical counterexample.
Section 4 below also covers covariance shapes varying with n.

At exact eta=0 the nontrivial receivers in QHC6 are inadmissible.
The statement does not silently interchange that exact-cap limit with
the power limit. Its conclusion follows from the quantitative product
in QHC5 along the actual positive-slack sequence.


## 4. Uniformity over ALL covariance shapes

The preceding proof did not use a norm, condition number, or singular
value of B in QHC4. This permits a stronger uniform statement than the
fixed-shape wording of NHP. Fix d,sigma and put

    D=diag((1+1/sigma)I_d, (1/sigma)I_d),
    Q=tr D=d(1+2/sigma).

For ANY positive definite 2d-by-2d covariance shape Gamma, use the
standardized observer

    G_r(Y)=r^(-Q)(det Gamma)^(-1/2) Z_p^(-1)
               exp[-phi(Gamma^(-1/2) S_r^(-1)Y)],
    S_r=diag(r^(1+1/sigma)I_d,r^(1/sigma)I_d).

Gamma may change between stages, but is fixed throughout the age
variable r of each complete current. At fixed Y, direct differentiation
with U=Gamma^(-1/2)S_r^(-1)Y gives QHC2 with

    A_Gamma=Gamma^(-1/2)(D Gamma+Gamma D^T)Gamma^(-1/2),
    tr A_Gamma=2 tr D=2Q.                                (QHC10)

No commutation of Gamma and D is used: the trace equality follows
by cyclicity separately for the two terms. A_Gamma is symmetric,
although it need not be positive definite. Its largest eigenvalue
satisfies

                         a_+(Gamma)>=Q/d>0.              (QHC11)

The full mark matrix is `B=Gamma^(-1/2)(I_d,I_d)^T`, which is
injective. At each stage choose its own top-eigenvalue output ray.
Because the clock inequality is required at EVERY output, that choice
is legitimate even when Gamma depends on n and eta.

Consequently QHC8--9 hold with constants independent of Gamma, for
example

    c_*=p Q/(4d C_p),
    C_*=Q+c_* C_p 2^(p/2),
    gamma>=c_*(n-1)artanh(eta)-C_*.
                                                               (QHC12)

The large-N proof uses QHC11 in the nonnegative square bracket in
QHC7, and the small-N proof still uses U=0. Arbitrarily ill-conditioned
covariances and arbitrary scalar amplitudes are included. Thus a
sequence of covariance shapes cannot restore a bounded clock while
its powered cap receiver tends to zero, as long as this radial profile
is retained and the scalar current is minimized separately.

The same conclusion is uniform for any varying exponents
`2<p_n<=P<infinity`. One can replace c_* by the positive infimum of
`pQ/(4d C_p)` over `2<=p<=P`, and enlarge C_* to the finite supremum
of the corresponding small-N constants. Convexity and every gain-set
estimate used above hold on this compact exponent range. A sequence
p_n tending to infinity, genuinely nonradial profiles, age-dependent
shapes with their extra derivative, and law-averaged shared-output
constraints remain outside the conclusion.

Version record: the complete fixed-shape v1, blob
`d3821bd0023e7eee86e9fa52fa473fba46bd355a`, is preserved in
`../versions/root_quantitative_high_power_cap_clock_obstruction_v1.md`.
Its independent audit is preserved separately before extending the
review to the present covariance-uniform version.


## 5. Every fixed smooth convex radial profile has the same qualitative obstruction

The covariance-uniform conclusion is not special to powers. Let
`phi(U)=varphi(|U|)` be any FIXED C2 convex radial function on
R^(2d), with varphi nondecreasing and unbounded. Such a function is
eventually strictly increasing and grows at least linearly, so
exp(-phi) is integrable. Additive constants in phi cancel from all
observer ratios. Keep the same finite-power scalar model QHC1 and
its fixed-stage full stable integrability assumptions; the local C2
and compact receiver interval justify NHP's same quadratic negative
bound near zero.

For a mark in the gain set at radius r, the two receiving radii are
at most 3r and their profile values are at least varphi(0). Therefore

    M_U<= [varphi(3r)-varphi(0)]/2.                       (QHC13)

The standardized shape term for every covariance Gamma is now

    S_Gamma(U)=-Q+[varphi'(r)/(2r)] U^T A_Gamma U.
                                                               (QHC14)

For all sufficiently large N choose the unique eventually positive
radius

    r_N=(1/3) varphi^(-1)(varphi(0)+2N),
    N=(n-1)artanh(eta).

Use an eigenvector for the top eigenvalue of A_Gamma at this radius.
Equation QHC13 gives M_U<=N, so the exact receivers QHC6 are feasible
and the full scalar integral is nonpositive. Equations QHC11 and
QHC14 give the covariance-uniform lower bound

    gamma>=-Q+(Q/(2d)) r_N varphi'(r_N).                 (QHC15)

As N tends to infinity, r_N tends to infinity. Convexity gives
`r varphi'(r)>=varphi(r)-varphi(0)`, so the right side in QHC15
tends to infinity. Hence every fixed smooth convex radial observer
has a divergent separately minimized clock whenever its powered
positive-slack cap receiver tends to zero, UNIFORMLY over covariance
shapes changing between stages and over physical scalar amplitudes.

This final statement is qualitative: its rate depends on the fixed
radial profile. It neither asserts uniformity over arbitrary changing
profiles nor constrains the actual joint law, where all outputs share
one receiving field rather than independent scalar minimizers.

Version record: the covariance-uniform power-profile v2, blob
`b6a6ddd034ecd21b11b9540b226dadae666b44a7`, is preserved in
`../versions/root_quantitative_high_power_cap_clock_obstruction_v2.md`.
Version 3 adds only the present fixed-radial-profile extension and
updates the introductory scope.
