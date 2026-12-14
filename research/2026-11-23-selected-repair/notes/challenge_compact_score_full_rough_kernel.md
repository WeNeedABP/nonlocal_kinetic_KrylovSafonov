# A compact-score negative part for the whole rough kernel and capped copy

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **KCS37**.
Status: proved auxiliary kernel strengthening; independent audit requested.
No actual height-receiver product or complete current is paid here.

## 1. Exact input and unchanged observer

Read the complete CPC37 source
`root_capped_copy_pointwise_score_clock.md`, exact Git blob
`8ca4704a3cc448a36695251a4299af281a84eb4e`, with its independent
audit `1845b1ebd49f7dde488a9f4fa95615109420a042`; and GSC37,
`potential_gaussian_negative_kernel_score_clock.md`, exact
`ce1767a307c609feac6bdcec4697eb7304b337fa`, with audit
`d8ad894ad275ba2a946f26cacf4f71138077be3b`.

CPC C11 bounds the complete rough kernel/copy negative part by a
decaying score clock. Its proof retains enough positive full-floor
tail to strengthen this to compact score support. The same fixed
observer intensity and its literal own-time cap can be used.

Let K be a positive phase Gaussian, and let

    L^T Gamma^(-1)L=kappa^2 I_d,
    xi=kappa^(-1)L^T Gamma^(-1)e, rho=|xi|.

Fix an arbitrary increment-even row q(z,w) in [a,b]. Write

    q=a/4+q_0, q_0=a_0+r, a_0=3a/4,
    0<=r(z,w)<=Q=b-a.

Let B_(c,b0) be CPC's actual capped variance-copy operator, with
the already admissible fixed choice 0<c<=c_* a_0. In particular
the variance cap b0 may be the actual RTO own-time cap. This note
does not change the original optimizer or construct a second law.

## 2. A uniform rough negative part and a growing positive floor

Use CPC's exact scalar variance integral

    I(rho)=int_0^infinity [R_u(rho)-1]u^(-1-sigma/2)du,
    R_u(rho)=(1+u)^(-d/2)
                   exp[rho^2 u/(2(1+u))].               (K1)

Then L_1K=c_(d,sigma) kappa^sigma K I(rho). CPC's proof gives,
uniformly in the normalized cap kappa^2 b0, for rho>=R_CPC,

    (a_0 L_1K-B_(c,b0)K)/K
           >=(a_0/2)c_(d,sigma)kappa^sigma I(rho).       (K2)

The exact paired Gaussian ratio of GSC also gives the simpler
uniform estimate

    L_rK/K>=-C_(d,sigma)Q kappa^sigma.                 (K3)

Indeed cosh(xi.u)>=1, so its negative-part integrand is bounded by
1-exp(-|u|^2/2). This has a finite full stable integral for every
0<sigma<2. Equation K3 retains all physical marks and uses no
regularity of r in its source or mark.

On the variance interval 1<=u<=2, R_u(rho) is at least
3^(-d/2)exp(rho^2/4). The entire negative part of I is bounded by
the fixed CPC constant. Therefore

    I(rho)>=c_1 exp(rho^2/4)-C_1,                    (K4)

after changing positive structural constants. In particular one
can choose a finite R_*=R_*(d,sigma,Q/a_0)>=R_CPC such that

    (a_0/4)c_(d,sigma)I(rho)>=C_(d,sigma)Q
                                      for rho>=R_*. (K5)

The threshold can be bounded by a structural constant times
sqrt(1+log(1+Q/a_0)); no parameter involving H, the classical stage,
the covariance, or its cap enters it.

## 3. Complete pointwise kernel conclusion

Adding K2 and K3 and then using K5 proves, for rho>=R_*,

    L_(q_0,z)K-B_(c,b0)K
                 >=(a_0/4)L_1K>=0.                  (K6)

For rho<=R_*, CPC's compact-score calculation bounds the floor and
capped copy by C kappa^sigma K, uniformly in b0, while K3 bounds
the remaining negative part. Consequently

    L_(q_0,z)K-B_(c,b0)K
       >=-C_(d,sigma,a,b) kappa^sigma K
                                      1_(|xi|<=R_*). (K7)

This is the whole arbitrary rough row q_0, not only its constant
floor. Compared with CPC C11, the adverse kernel clock has compact
score support. The separate physical row a/4 has not entered K7.
The positive portion used in K2--K6 has, however, been spent in this
comparison and cannot simultaneously pay another receiving term.

For any nonnegative old loss ell(z,y), multiplication and integration
give the exact frozen-kernel consequence

    int mu(dz)dy ell(z,y)
              [L_(q_0,z)K(y-z)-B_(c,b0)K(y-z)]
       >=-C int mu(dz)dy K(y-z)ell(z,y)kappa^sigma
                                      1_(|xi|<=R_*). (K8)

The same old decision and source fields must be used in ell. This
inequality is valid before observer averaging, even though ell may
depend on the realized covariance. Its clock is dominated by the
fixed-output score clocks of GSC, so those actual-history clock
bounds remain available with a structural constant.

## 4. Scope and the current hinge problem

For HCC's hinge loss, the literal current also contains receiving
heights and their joint Bregman terms. It is not just K8. Replacing
those heights by their sender values can consume the positive
incoming floor used in K6. No such replacement is authorized by
this note. Likewise K8 alone concerns the linear old-loss copy;
the exact finite-copy adaptation must be retained or incorporated
through ACD's whole averaged-copy identity.

KCS identifies a narrower target for a future complete comparison:
the kernel itself does not force a growing score power. Any such
power in a completed hinge estimate comes from the true height,
decision, or whole-copy interfaces. Whether their sum can retain
the compact-score bound is still unproved. The unrestricted target
and the complete current gate remain open.
