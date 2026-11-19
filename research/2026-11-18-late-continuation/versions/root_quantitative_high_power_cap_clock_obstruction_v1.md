# Vanishing power-cap receivers force a divergent fixed-shape scalar clock

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **QHC31**, version 1.
Status: proved method obstruction; independent audit requested.
This is not a counterexample to an actual native history or to the target.

NHP31 left shrinking cap slack open. For the fixed radial super-Gaussian
profile used there, its same exact zero-curvature receiver choice gives
a quantitative lower bound. The clock grows at least linearly in
`(n-1) artanh(eta)`. Consequently even a shrinking slack cannot keep
this separately minimized clock bounded while the literal powered cap
receiver tends to zero. No claim about a shape depending on n is made.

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
profiles varying with n, or a full classical counterexample.

At exact eta=0 the nontrivial receivers in QHC6 are inadmissible.
The statement does not silently interchange that exact-cap limit with
the power limit. Its conclusion follows from the quantitative product
in QHC5 along the actual positive-slack sequence.
