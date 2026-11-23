# IAC36 — The receiving conjugate for an action inside logarithmic height

21 November 2026 UTC. Author: `/root/height_particles`. Version 2.
The exact first candidate `c97e3b7e820a8bf3f3ce93d7db9c62a7eb5492b0`
is preserved in `../versions/particle_inside_action_receiving_conjugate_and_coercivity_c97e3b7e.md`.
**Auxiliary full-original-row theorem; independent audit requested.**

The action-inside-height weight used in LKA/PLP has a different scalar
conjugate from the separable WTA product. Its normalized conjugate is
convex decreasing and has a height-uniform positive affine cost.
The full kinetic action curvature remains explicit. The final section
states why the resulting point-value estimate is not a native closure.

## 1. Arbitrary fixed tail power and the exact scalar minimum

Fix ANY p>1, put q=1/p, and define

    T_p(U)=integral_U^infinity exp(-s^p)ds,
    kappa(U)=exp(-U^p)/T_p(U),
    b_R(U)=U kappa(U),       U>=1.                    (I1)

This section does not require WTA's contrast-dependent restriction on
q. Its tail identity and hazard bounds remain valid for every p>1:

    p U^(p-1)<=kappa(U)<=p 2^(1-q) U^(p-1).           (I2)

For a real action increment A define

    chi_U(A)=inf_(Z>=1) {
       T_p(Z)/T_p(U)-1+kappa(U)(exp(-A)Z-U) }.         (I3)

The unique minimizer is

    Z_*(A)=max(1,(U^p+A)_+^q).                        (I4)

Indeed the Z derivative is
`[-exp(-Z^p)+exp(-U^p-A)]/T_p(U)`, which is increasing in Z
and vanishes at the displayed interior point. The boundary condition
gives the maximum with one. This is an exact global minimization.

If f_U denotes the WTA scalar conjugate, defined algebraically for
this p whether or not its affine stable integral is positive, then

    chi_U(A)=exp(-A)f_U(A)
                         +(exp(-A)-1)(1+b_R(U)).       (I5)

The relation is obtained by multiplying the original f_U minimization
by exp(-A). No receiver is chosen differently in different terms.

## 2. Convexity and uniform normalized bounds

The envelope derivative in I3 is

    chi_U'(A)=-kappa(U)exp(-A)Z_*(A).                  (I6)

Thus chi_U is C1 and decreasing, with

    chi_U(0)=0,       chi_U'(0)=-b_R(U),
    chi_U(A)>=-1-b_R(U).                              (I7)

Away from its single joining point, its second derivative is

    chi_U''(A)=kappa(U)exp(-A)Z_*(A)
                   [1-q/(U^p+A)]

on the interior branch, and `kappa(U)exp(-A)` on the boundary
branch. The interior branch has U^p+A>=1. Hence, also in the
distributional sense at the C1 joining point,

    chi_U'' >=(1-q)(-chi_U')>0.                       (I8)

Put phi_U=chi_U/b_R and a=1-q>0. Integrating I8 from zero in each
direction gives

    phi_U(A)>=[exp(-a A)-1]/a,
    phi_U(A)>=-A,
    phi_U(A)>=-(1+1/p).                               (I9)

For example, writing z=-phi_U'>0, I8 says z'<=-a z and z(0)=1.
For positive A this gives z(A)<=exp(-a A), and for negative A it
gives z(A)>=exp(-a A); integrating proves the first inequality.
The second is the tangent inequality for a convex function, and
the third follows from I2 and I7.

On every fixed bounded A interval, phi_U' is bounded uniformly over
U>=1. This follows directly from

    |phi_U'(A)|=exp(-A)Z_*(A)/U
              <=exp(|A|)(1+|A|)^q.                  (I10)

These facts supply both a positive paired affine annulus and a
uniform integrable negative envelope for nonaffine action costs.

## 3. Full original-row coercivity with a true action remainder

Let 0<sigma<2 and let the ORIGINAL row satisfy
`lambda<=k(w)=k(-w)<=Lambda`. Choose any finite list of exponents
r_j>max(1,sigma). Suppose A(0)=0 and

    A(w)<=zeta.w+sum_j c_j |w|^(r_j),       c_j>=0.    (I11)

Use a paired principal value, or its lower truncated limit when
appropriate. Then

    PV integral chi_U(A(w)) k(w)|w|^(-d-sigma)dw
       >=b_R(U) [ c_0 |zeta|^sigma
                              -C sum_j c_j^(sigma/r_j) ]. (I12)

The constants depend on the fixed exponents, p, and the structural
row tuple, but not on U. If the positive side of the integral is
infinite, the inequality has its extended-value meaning. In the
nonnegative action application below the entire paired integral
is finite at a classical source.

### Proof of I12

Because phi_U is decreasing, I11 reduces the lower bound to the
model pair with arguments

    +zeta.w+B(w),       -zeta.w+B(w),
    B(w)=sum_j c_j |w|^(r_j).

Convexity and I9 give

    phi_U(zeta.w+B)+phi_U(-zeta.w+B)
        >=2phi_U(B)
        >=-C min(B,1)
        >=-C sum_j min(c_j|w|^(r_j),1).               (I13)

Each term has stable integral `C c_j^(sigma/r_j)`. Thus every
possible negative part is paid on the full original mark space.

For zeta nonzero, scale w=|zeta|^(-1)y and rotate its direction
to the first axis. On one fixed annulus-cone with 1<=y_1<=2 and
|y|<=3, I9 gives for the affine pair

    phi_U(y_1)+phi_U(-y_1)
       >=(2/a)(cosh(a y_1)-1)>=a.                    (I14)

By I10 this positive margin persists uniformly in U if every
`c_j |zeta|^(-r_j)` is smaller than one fixed sufficiently small
constant. The original lower row supplies a positive contribution
`c |zeta|^sigma` on that cone. Shrink the fixed smallness constant
again so that the total negative bound I13 consumes at most half
that contribution. This proves I12 in the small-remainder case.

In the complementary case at least one c_j has
`c_j>=c_* |zeta|^(r_j)`. Hence the proposed positive term is bounded
by a structural multiple of `sum_j c_j^(sigma/r_j)`; the global
lower bound I13 proves I12 after enlarging C. The zero-score and
zero-remainder cases follow directly from the same inequalities.

The MODEL pair has local bound `O(|w|^2+sum |w|^(r_j))`, which is
integrable because sigma<2 and r_j>sigma. A classical smooth actual A
has the corresponding local paired integrability. The one-sided
hypothesis I11 alone can leave an infinite positive side, as allowed
in the theorem. There is no requirement r_j<=2. In particular the
superquadratic action exponent beta can be retained on the full tail.

## 4. Why I3 is the correct original receiving remainder

Freeze a nonnegative explicit cost C(z), a constant label value i,
and a constant nonnegative shift theta_i. Set

    U=(1+epsilon F(z))exp(C(z)+theta_i),
    W(z)=T_p(U)/T_p(1).

At a true original receiver z'=z+(0,w), put

    A(w)=C(z')-C(z),
    Z=(1+epsilon F(z'))exp(C(z')+theta_i)>=1.

The original height tangent coefficient is

    -partial_F W/W=epsilon exp(C+theta_i)kappa(U).

Therefore its exact normalized combined receiving remainder is

    [W(z')-W(z)-partial_F W(z)(F(z')-F(z))]/W(z)
      =T_p(Z)/T_p(U)-1
                      +kappa(U)(exp(-A(w))Z-U)
      >=chi_U(A(w)).                                  (I15)

The actual constraint is stronger than Z>=1. Relaxing it only lowers
the expression and is legitimate. It does not identify the true
receiving height with the minimizing value I4.

If the label is not frozen, PLP36 pays the entire discrepancy at each
bounded native plateau contact, after the native alpha is chosen in
its stated order. The proofs of its derivative and birth estimates
use only p>1, so they also apply to the present arbitrary fixed p.
No source inequality for the unweighted exponentiated label height
is needed.

## 5. The directed kinetic action: exact remaining curvature

Now suppose 1<sigma<2 and use LKA36's directed control action C_h,
with beta=sigma/(sigma-1)>2 and intensity gamma>0. Write

    S_h=diag(h^(1+1/sigma)I,h^(1/sigma)I),
    Z_0=S_h^(-1)(x,v),
    K_gamma=gamma^(-1/(sigma-1)).

The unit action is C2 and homogeneous of degree beta, with equivalent
phase norm bounds. Its Hessian is bounded on the unit sphere. Taylor's
formula and homogeneity therefore give, for physical velocity marks,

    C_h(z+(0,w))-C_h(z)
       <=grad_v C_h(z).w
         +C K_gamma |Z_0|^(beta-2) h^(-2/sigma)|w|^2
         +C K_gamma h^(-beta/sigma)|w|^beta.           (I16)

Apply I12 with the two powers 2 and beta. Since
`sigma/beta=sigma-1` and
`sigma(beta-2)/(2beta)=1-sigma/2`, one obtains

    L_k chi_U(Delta C_h)
       >=b_R(U) [c_0 |grad_v C_h|^sigma
          -(C/(gamma h))(1+C_h^(1-sigma/2))].          (I17)

The complete negative term is real. It includes the vertical
curvature coming from a spatially displaced contact even when
grad_v C_h vanishes there. No full phase gradient is substituted
for the physical vertical score.

At an actual action-inside-height maximizing contact, the directed
shrinking-age material derivative of the weight is

    -W b_R(U)(gamma/sigma)|grad_v C_h|^sigma.

Thus a fixed structural gamma with gamma/sigma<=c_0/2 is absorbed
by I17. The negative curvature term in I17 remains afterward.

## 6. A direct single-field consequence, and its limitation

For the single-field infimum of LKA36, let

    R_h(t,z)=inf_a[log(1+epsilon F(t,a))+C_(T-t)(a-z)].

At an attained smooth legal contact, the bounded weight
`T_p(exp(R_h))/T_p(1)` is the global maximum over the original
contact variable a. The original jump generator of that contact
test is nonpositive. The exact original material/height source and
I15--I17 therefore imply

    (partial_t+v.grad_x)R_h+c_1|grad_v R_h|^sigma
       <=epsilon A+(C/(gamma h))(1+R_h^(1-sigma/2)),
    h=T-t.                                             (I18)

Here C_h<=R_h and the source factor is exactly
`epsilon/(1+epsilon F_contact)<=epsilon` after division by W b_R.
This statement has the same attained smooth-contact or test-function
scope as LKA; no averaged martingale law is being asserted.

The elementary characteristic ODE obtained from I18 permits growth
of order `(1+log(1/h))^(2/sigma)` for R_h. The native two-colour
geometric obstruction only forces logarithmic-height growth of order
`log log(1/h)` in a crude common-center minimum. Those two bounds
are compatible. Changing p does not fix this single-point gap,
because the maximizing value R_h itself is independent of the final
monotone weight.

Thus I17 pays the full action Hamiltonian with an original-row gain;
it does not pay the remaining curvature, establish a mixed-label
averaged contact estimate, or resolve the research target.

## 7. A local diagnostic for replacing logarithmic height

The uniform scalar convexity is tied to the logarithmic height
geometry. To state a precise limited observation, take a smooth
increasing concave transform R(F), and a smooth decreasing convex
weight w on its transformed variable. At an interior source F>0,
suppose the receiving minimizer through F is globally valid locally
and has positive second derivative in F. For an additive action
increment A the normalized minimum is

    j(A)=inf_Y [w(R(Y)+C+A)/w(R(F)+C)-1
                  -w'(R(F)+C)R'(F)(Y-F)/w(R(F)+C)].

Implicit differentiation at A=0 gives

    j''(0)/(-j'(0))
       = k_R w''/[w''-w' k_R] <= k_R,
    k_R=-R''(F)/(R'(F))^2.                            (I19)

All w derivatives in I19 are at R(F)+C. Its denominator is positive
under the stated positive receiving-Hessian hypothesis. When w''>0,
the ratio is equivalently `k_R/[1+(-w'/w'')k_R]`; the undivided
form also covers w''=0. For R=log(1+epsilon F),
k_R=1. For R=(1+F)^a with 0<a<1,
`k_R=(1-a)/[a(1+F)^a]`, which vanishes at large F. Consequently
a height-uniform local affine convexity margin of the kind used in
I14 cannot be carried over to a faster-growing power height merely
by changing the outer weight. This is a local diagnostic, not an
impossibility theorem for a different global receiving estimate.

## Exact inputs and provenance

* WTA36, `particle_weibull_tail_height_affine_coercivity.md`,
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`: tail identity and the
  separable conjugate used algebraically in I5.
* LKA36, `particle_log_height_kinetic_action_and_matched_contact_debit.md`,
  `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`: exact directed action,
  its smoothness/scaling, and native contact geometry.
* PLP36, `particle_native_plateau_label_weighted_receiver_payment.md`,
  `a0e24bf207cfae93bd19134e40255927b2f4c8f2`: the separate complete
  label-changing receiver payment at native plateau contacts.

The inside-action scalar minimum, its uniform convexity, the full-row
remainder estimate, and the stated contact consequence were derived
in this note. The original-row lower bound is used through the finite
positive cone in I14; the measurable row is never differentiated.
