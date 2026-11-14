# A strict nonlocal positive adjoint profile outside spatial L2

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **SAP**, version 1.
Status: proved positive stationary ADJOINT PDE profile in dimension one,
for sigma sufficiently close to 2 from below; independent audit requested.
The measure is locally finite, not a finite invariant probability.
No realization from bounded-spatial native initial sources is asserted.

This result tests the proposed strong mixed-norm gate. It does not
refute the exact backward Holder target, and it leaves an exponent
near L1 as a viable projected-occupation goal.

## 1. Statement and normalization

Let L_s denote the one-dimensional symmetric stable generator with
Fourier symbol -|eta|^s, 0<s<2; put L_2=partial_vv. Its Levy density
is c_s |w|^(-1-s), with c_s>0 and c_s comparable to 2-s near s=2.

There exist m in (5/2,3), sigma_* in (1,2), and positive constants
c,C such that, for every sigma in (sigma_*,2), there are a measurable
scalar coefficient a_sigma and a positive locally finite density f_sigma
on R_x times R_v satisfying

    c<=a_sigma(x,v)<=C,
    -v partial_x f_sigma+L_sigma(a_sigma f_sigma)=0
                                         in distributions. (SAP1)

Thus the original row is q_sigma(x,v,w)=c_sigma a_sigma(x,v),
independent of w and in particular ORIGINAL-INCREMENT-EVEN, with
strict positive stable comparability at every fixed sigma<2.

The entire velocity marginal is

    rho_sigma(x)=int_R f_sigma(x,v)dv
                =C_sigma |x|^(-(m-1)/(sigma+1)),
    0<C_sigma<infinity.                              (SAP2)

It is locally integrable and not locally L2. It does belong locally
to L^r for every 1<=r<(sigma+1)/(m-1), and this upper threshold is
strictly greater than one. SAP1 therefore excludes a blanket L2
claim for all positive adjoint PDE solutions, not every L^(1+epsilon)
claim or an actual bounded-source occupation theorem.

## 2. The local profile used for the perturbation

LAP, `local_angular_adjoint_profile_and_strong_norm_warning.md`,
constructs a positive profile psi_2 for one fixed contrast R=1000.
Choose its root alpha_* in (-1,-1/2) and put m=2-alpha_*.
For x>0 its local adjoint density is

    h_2=x^(-m/3)psi_2(v/x^(1/3)),       f_2=h_2/a_2,
    a_2=Lambda on v>0,                a_2=lambda on v<0.

The properties of psi_2 used below, all proved by LAP's explicit
ODE construction, are:

1. psi_2>0, psi_2 is C2 and its second derivative is Lipschitz.
   It is smooth separately on each side of zero, and
   psi_2(0)=1, psi_2''(0)=0.
2. On a neighborhood of zero, the a.e. third derivative is strictly
   negative and bounded away from zero on both sides. Its limiting
   values are -m/(3Lambda) and -m/(3lambda).
3. psi_2(y)=C_+ y^(-m)(1+O(y^(-3))) as y->+infinity,
   and psi_2(y)=C_- |y|^(-m)(1+O(|y|^(-3))) as y->-infinity,
   with positive coefficients and corresponding differentiated
   asymptotics.
4. The transported tails of phi_2=psi_2/a_2 agree:
   C_+/Lambda=C_-/lambda>0.

In particular psi_2 and its first two derivatives are integrable.

## 3. The second matching condition is another fractional curvature

Put beta=m-2 in (1/2,1). For sigma close to 2 define

    tau_sigma=sigma+1-m=sigma-beta-1 in (0,1).         (SAP3)

For every sufficiently regular integrable psi with the tails above,

    int_R |y|^beta L_sigma psi(y)dy
                  =-c_(sigma,beta)L_(tau_sigma)psi(0),
    c_(sigma,beta)>0.                                (SAP4)

Here is a direct justification. Represent |y|^beta as a positive
constant times int_0^infinity(1-cos(eta y))eta^(-1-beta)deta.
The integral of L_sigma psi is zero. Fourier transformation leaves
a positive constant times int_0^infinity eta^(sigma-beta-1)
Re(psihat(eta))deta, which is the negative of L_(tau_sigma)psi(0)
up to a positive normalization. Annular eta truncation justifies
the calculation first. The limit is absolute: psihat=O(eta^(-2))
at infinity, tau_sigma<1, and the physical weighted L_sigma psi
integral is finite by the tail estimates in Section 6.

The same identity at sigma=2 is valid with L_2 psi=psi''.
LAP's equal transported tails give

    L_2 psi_2(0)=0,
    L_(3-m)psi_2(0)=0.                               (SAP5)

Thus the two needed constraints are linear functionals on one
positive profile, rather than a nonlinear kernel matching problem.

## 4. Two compact corrections impose both exact constraints

Choose two fixed smooth even compactly supported functions b_1,b_2.
Let b_1(y)=y^2/2 near zero. Let b_2 be nonnegative, nonzero, and
supported away from zero. Then

    b_1''(0)=1,       b_2''(0)=0,
    L_(3-m)b_2(0)>0.

The matrix

    M_sigma = [ L_sigma b_1(0)       L_sigma b_2(0)
                L_tau b_1(0)         L_tau b_2(0) ]

converges, as sigma increases to 2, to a triangular matrix with
nonzero diagonal. It is therefore invertible near 2. Solve the
two linear equations for e_1(sigma),e_2(sigma) and set

    psi_sigma=psi_2+e_1 b_1+e_2 b_2,
    L_sigma psi_sigma(0)=L_tau psi_sigma(0)=0.         (SAP6)

Moreover e_1,e_2=O(2-sigma). Indeed L_sigma psi_2(0)=O(2-sigma):
its second derivative vanishes at zero and its paired increment
is O(|w|^3) there. The other residual is O(2-sigma) by differentiating
the integrable fractional-curvature kernel in its order near 3-m.
The inverse matrices are uniformly bounded.

The corrections have fixed compact support. Since psi_2 has a
strict positive minimum on that support, psi_sigma>0 for sigma
sufficiently close to 2. Its two polynomial tails are unchanged.

## 5. Recover the positive transported profile

For z>0 define

    phi_sigma(z)=-(sigma+1)z^(-m)
                      int_0^z r^(m-2)L_sigma psi_sigma(r)dr,

    phi_sigma(-z)=(sigma+1)z^(-m)
                      int_0^z r^(m-2)L_sigma psi_sigma(-r)dr. (SAP7)

These formulas solve exactly

    -y^2 phi_sigma'(y)-m y phi_sigma(y)
                              =(sigma+1)L_sigma psi_sigma(y). (SAP8)

We check positivity in three regions rather than assuming it from
pointwise convergence at the interface.

### 5a. A fixed neighborhood of zero

The function psi_2' is strictly concave on a fixed small interval:
its a.e. second derivative is bounded above by a negative constant.
For y in a smaller interval and sufficiently small w,

    delta_w^2 psi_2'(y)<=-c w^2.

Its contribution to L_sigma psi_2' is negative with structural size
because c_sigma/(2-sigma) stays between positive constants. The
remaining w-tail is O(2-sigma), and the compact corrections to
L_sigma psi_sigma' are also O(2-sigma). Hence, uniformly near zero,

    -C<=(L_sigma psi_sigma)'<=-c<0.                  (SAP9)

Differentiation commutes with L_sigma here: psi_sigma' is C1,1,
has integrable tails, and its paired second increment is O(w^2).
Combining SAP9 with L_sigma psi_sigma(0)=0 in SAP7 gives

    c<=phi_sigma(y)<=C

on that entire neighborhood, on both sides of zero. In particular
no uniform convergence to the discontinuous local phi_2 at zero
has been used. Define phi_sigma(0) by its common positive limit.

### 5b. Compact sets separated from zero

L_sigma psi_sigma converges uniformly on compact sets to psi_2''.
The formulas SAP7 consequently converge, uniformly away from zero,
to the positive local transported profile phi_2=psi_2/a_2.
This gives a uniform positive lower bound on every fixed intermediate
compact region.

### 5c. The two full tails

Let

    I_+(sigma)=int_0^infinity r^(m-2)L_sigma psi_sigma(r)dr,
    I_-(sigma)=int_0^infinity r^(m-2)L_sigma psi_sigma(-r)dr.

They converge to their local values, where I_+<0 and I_->0.
Equation SAP4 and the second constraint SAP6 give I_++I_-=0 exactly.
Their common nonzero magnitude is therefore bounded below near 2.
The tail remainders in SAP7 are uniformly small relative to this
magnitude. Thus, with one positive C_sigma bounded above and below,

    phi_sigma(y)=C_sigma |y|^(-m)(1+o(1))
                      as y->+infinity AND y->-infinity, (SAP10)

uniformly for sigma sufficiently close to 2. Together with 5a--5b,
this proves

    phi_sigma>0,
    0<c<=psi_sigma/phi_sigma<=C<infinity.              (SAP11)

## 6. Full-tail bounds and passages used above

For |y| large, split the paired L_sigma integral into |w|<=|y|/2
and its complement. Differentiated polynomial decay pays the first
part by C|y|^(-m-sigma), uniformly near sigma=2. For the complement,
the receiving mass is bounded by
C c_sigma |y|^(-1-sigma)||psi_sigma||_1, and the sending term by
C c_sigma |y|^(-m-sigma). Therefore

    |L_sigma psi_sigma(y)|
       <=C[|y|^(-m-sigma)+c_sigma |y|^(-1-sigma)].     (SAP12)

No physical mark cutoff is removed by a formal cancellation.
Choose sigma_* also larger than m-1. The bound SAP12 is integrable
against |y|^(m-2) uniformly for sigma in (sigma_*,2), and its tail
integral tends uniformly to zero. It justifies the convergence and
tail remainders used in 5c, as well as SAP4. In fact SAP10 has an
error O(|y|^(-sigma-2)) after the leading |y|^(-m) term. The
derivative has the corresponding differentiated bound.

## 7. The exact nonlocal adjoint solution

For x>0 set y=v/x^(1/(sigma+1)) and define

    h_sigma(x,v)=x^(-m/(sigma+1))psi_sigma(y),
    f_sigma(x,v)=x^(-m/(sigma+1))phi_sigma(y),
    a_sigma=h_sigma/f_sigma.

For x<0 reflect all three functions simultaneously in (x,v).
SAP11 proves the positive scalar bounds in SAP1. Stable scaling
and SAP8 give

    v partial_x f_sigma=L_sigma h_sigma

for x nonzero, including the v=0 interface by SAP6--9. By SAP10,
the two x-traces of f_sigma at any nonzero v coincide. The error
estimate following SAP12 makes the spatial derivative locally
integrable there. Thus the difference in SAP1 is supported only
at the phase origin.

The kinetic dilation is (x,v)->(r^(sigma+1)x,r v), of homogeneous
dimension Q=sigma+2. The remaining distribution would have degree
-(m+sigma)=-Q-(m-2), where 0<m-2<1. A distribution supported at
one point is a finite sum of derivatives of its delta mass; their
degrees are -Q-j(sigma+1)-k for nonnegative integers j,k. None
has an extra degree strictly between zero and one. The remaining
distribution is therefore zero. This proves SAP1 globally.

All terms define distributions legitimately. The density is locally
integrable because m<Q; its full velocity tail is |v|^(-m); and
L_sigma of a compact test decays as |v|^(-1-sigma). These bounds
also make the full nonlocal pairing finite on compact spatial sets.

Changing variables v=x^(1/(sigma+1))y proves SAP2. Since m>5/2
and sigma<2, 2(m-1)>sigma+1, so rho_sigma is not locally L2.
Since m<sigma+1<sigma+2, the stated threshold for L^r is greater
than one and the density is locally integrable.

## 8. What this does and does not decide

SAP is an exact strict-nonlocal positive ADJOINT PDE example for
an admissible scalar original-even stable row. It shows that an
unqualified mixed L2 norm cannot be inferred merely from positivity,
the adjoint equation, and stable comparability.

The example has infinite total spatial mass and a singular spatial
profile already built into its stationary state. A finite genuine
source/kill realization, and especially realization from the native
bounded-spatial or product sources in their prescribed chronology,
have not been proved here. No generic actual-law occupation theorem
is declared false on the strength of this PDE calculation alone.

Nor does SAP obstruct the near-L1 projected capacity estimate that
would suffice for the wider research route. Its marginal retains a
nontrivial range of L^(1+epsilon) exponents. The next positive goal
should allow such a weaker exponent instead of silently requiring
the L2 pair-potential gate.

