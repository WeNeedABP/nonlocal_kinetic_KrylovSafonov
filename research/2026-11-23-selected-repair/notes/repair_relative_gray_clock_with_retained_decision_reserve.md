# A complete gray clock with a retained decision reserve and the exact linear R debit

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **RGC37**.
Status: **self-reviewed auxiliary theorem; independent audit requested**.
This is a complete weaker current estimate, not the missing sublinear-R
estimate and not a resolution of the unrestricted target.

## 1. Statement and frozen inputs

Keep the classical complementary caps, one actual source-feasible
annular law with full stable floor, and common future buffer of ACK37,
`repair_complete_current_and_averaged_knapsack.md`. Explicitly,

    0<=f_i<=H, max(f_0,f_1)=H,
    q=a+r 1_E, 0<=r<=b-a, q(z,w)=q(z,-w),
    (Y+L_q)f_i+delta J_i<=C(t)+eta,
    u(t)=int_t^S[C(s)+2eta]ds, fhat_i=f_i+u(t).

The law has conserved probability mass one. Fix B>0 and put
`beta=B/H`, `ell=exp(-B)`, `s=exp(-beta u)`.
All receiving values and the full stable background are retained.

For R above the structural threshold specified below, construct the
RTO independent capped future covariance with the explicitly chosen
intensity `c=a/2`. This is a permitted variant of RTO: its copy proof
requires only `c<=kappa_R a`, and its law/continuity/fine-strip proof
uses the same positive intensity and CFC moments. The annular feedback
still optimizes the covariance-AVERAGED raw R-functional on its one
actual marginal. In fact the inequality below uses source feasibility
and row bounds only; it needs no additional optimizer property.

Let

    F_0(Gamma)=N(Gamma)-U >=0,
    Ehat(t)=(1+ell)-s(t) int(g_0+g_1)dmu_t >=0,
    Fhat_R(Gamma)=s F_0(Gamma)-R Ehat,
    F(t,T)=E_Gamma Fhat_R(Gamma).

At every positive terminal age, the complete derivative satisfies

    dF/dt >= (a/4) E_Gamma Phat_Gamma
                         - gamma/(T-t) [F+R Ehat],          (R1)

where gamma is finite and independent of H,R, the prior, controlled
annulus and classical stage. It may depend on the structural tuple,
B, the fixed covariance cap amplitude and terminal band. The nonnegative
actual source-completion terms may also be retained in R1.

Here Phat is the full frozen-source decision Bregman current, defined
in section 2. The quantity in square brackets is exactly
`s E_Gamma F_0(Gamma)`, so it is nonnegative even when F is negative.

Frozen inherited inputs, read in full with their audits:

| ID | Exact note blob | Matching audit blob |
| --- | --- | --- |
| JCL35 | `c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58` | `570789198ec9087345d9cfbc75459ab445c54e47` |
| NFR35 | `458d6c63c06528355ea2416674d9b95c0b6781ea` | `dced7109b138086682bf3147b731bcb1a5807614` |
| RTO35 | `b892602da21bb595d11a16dc13a3cc885e57455c` | `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba` |
| PGC35 | `d51f6af0382a6a33828fdc439d07c9addbe04fd8` | `80b91d9b118cb35215c0cd1029a93376a3f517d7` |
| RFC35 | `524d3a50674e1c80bc045485cf6184657991ed2b` | `1e01d38a0dbc72c775dad1bc0f573cc31b89bdc7` |
| CFC35 | `9b4d41fb047eb8281481c3d0de39505b6f4ad87a` | `bab3fdbc01cd2fff6aec1afaa0cbe7361d289b5b` |
| SLO35 | `4ffe43a1adbaaf37816e643bd8aa0240c35c258b` | `21e5fcde59d9c83bca164248e8b13dd51f7f8cb8` |

All are in `research/2026-11-22-rigorous-transfer/` at integrated main
`fb881e69d8a65f99c6d090b5c3767608730d6bb9`. Their exact basenames are
recorded in ACK37 and that window's frozen SOURCE_INDEX.

## 2. A finite joint-to-frozen-height comparison

Work first at one fixed covariance Gamma and one calendar time. Use
the shifted dimensionless heights `z_i=beta fhat_i` and
`ghat_i=exp(-z_i)`. Every coordinate lies in one common interval
`[beta u,beta u+B]`. Let theta be the actual old Gaussian decision,
with `|theta|<=B/2`, and set

    L_0(z,theta)=ghat_0 e^theta+ghat_1 e^(-theta)
                                      -2sqrt(ghat_0 ghat_1),
    L_R=L_0+R(ghat_0+ghat_1-1-ell).

The elementary identity

    L_0(z,theta)
      =[sqrt(ghat_0)e^(theta/2)
                      -sqrt(ghat_1)e^(-theta/2)]^2 >=0      (R2)

will be used without a posterior-weight estimate.

For a source/receiver pair `(z,theta),(z',theta')`, write D_joint
for the full Bregman remainder of L_R and D_theta for the Bregman
remainder with z frozen at its SOURCE value. NFR proves

    D_joint >= (1-epsilon_R) D_theta,
    epsilon_R=exp(5B/2)/(R-cosh(B/2)).                      (R3)

Since the theta derivative of L_R equals that of L_0, adding its
linear theta term to R3 gives the exact useful comparison

    L_R(z',theta')-L_R(z,theta)-partial_z L_R.(z'-z)
      >= L_0(z,theta')-L_0(z,theta)-epsilon_R D_theta.
                                                               (R4)

The right side uses the ACTUAL old decision at its two outputs and
the source heights. No receiver height has been replaced in the left
side; R3 has already paid that difference with joint convexity.

At a physical velocity mark w in free coordinates, the output shift
is `L_t w=(-tw,w)`. Integrate R4 against the actual source measure and
its Gaussian observation, then pair the two signs with `nu(dw)/2`.
For the constant row one, the source-averaged theta tangent cancels
by the old decision Euler identity. Consequently

    P_Gamma = int nu(dw) int 2sqrt(a_0 a_1)(y)
                [cosh(theta(y+L_t w)-theta(y))-1]dy >=0     (R5)

is both its passive frozen-height current and its averaged D_theta
current. In this section the arrays a_i are formed from the shifted
features, so R5 is the Phat appearing in R1.

For a variable row `0<=q<=b`, D_theta is nonnegative pointwise,
and hence its weighted current is at most `b P_Gamma`. Splitting
`q=a+r` in the frozen-height passive current gives from R4

    J_completed(q)
      >= (a-epsilon_R b)P_Gamma + J_frozen(r).              (R6)

This comparison holds for the full row, not just a selected negative
part. Its loss is funded by a small part of the same-prior decision
reserve, and not by PGC's unweighted height action.

## 3. An even Gaussian pair bounds the frozen residual relatively

Let `K=K_Gamma`, `e=L_t w`, and
`kappa=||Gamma^(-1/2)L_t||`. For every y,z,w,

    K(y-z-e)+K(y-z+e)
      =2K(y-z) exp(-|Gamma^(-1/2)e|^2/2)
              cosh((Gamma^(-1/2)(y-z)).(Gamma^(-1/2)e))
      >=2K(y-z) exp(-|Gamma^(-1/2)e|^2/2).                (R7)

In particular its paired increment is bounded below by
`-2[1-exp(-kappa^2|w|^2/2)]K(y-z)`. At a fixed source z, the
frozen-height loss `L_0(z,theta(y))` is nonnegative by R2. Multiplying
R7 by that loss and the source row `0<=r(z,w)<=Q=b-a` is legitimate.
The full stable radial integral is finite because `0<sigma<2`:

    int [1-exp(-kappa^2|w|^2/2)]nu(dw)=C_(d,sigma)kappa^sigma.

The paired measure is nu/2, so the factor two in R7 cancels it.
After integrating all sources,

    J_frozen(r)
      >=-C_(d,sigma) Q kappa^sigma int C_0(z)mu(dz)
      =-C_(d,sigma) Q kappa^sigma [Nhat_Gamma-Uhat].     (R8)

All receiving tails remain in this estimate. The negative bound uses
only increment evenness and the row upper bound. It neither uses a
false uniform Gaussian shift likelihood ratio nor transfers an
unweighted action estimate through a posterior weight.

## 4. Pay the exact observer and retain a structural reserve

Choose

    R >= max{exp(B/2), cosh(B/2)+4(b/a)exp(5B/2)}.          (R9)

Then `epsilon_R b<=a/4` and `kappa_R a=(1-epsilon_R)a>=a/2`.
For the capped future covariance intensity c=a/2, the old-decision
trial and the covariance monotonicity in NFR/RTO give

    B_copy Nhat_Gamma <= (a/2)P_Gamma.                   (R10)

Combining R6, R8 and R10 yields

    J_completed(q)-B_copy Nhat_Gamma
       >= (a/4)P_Gamma
                    -C Q kappa^sigma [Nhat_Gamma-Uhat]. (R11)

The actual source completion is nonnegative: by A2 of ACK37 its
contribution is at least

    int sum_i |bhat_i,Gamma|(eta+delta J_i)dmu.          (R12)

Thus R11 plus R12 is a lower bound for the COMPLETE derivative at
this covariance, including the original field material terms. It
does not regard the weighted feature priors as passive laws.

## 5. Average on the independent clock with the correct correlation

For fixed actual prior and fields, `Nhat_Gamma-Uhat>=0` is increasing
under addition of positive semidefinite covariance: Nhat is the
integral of a concave homogeneous density functional, and Uhat has
no covariance dependence. Meanwhile kappa^sigma is decreasing in
that order. Both are functions of the SAME future Poisson covariance,
which is independent of the actual law.

The RFC/CFC product-Poisson association argument therefore gives

    E[kappa^sigma (Nhat_Gamma-Uhat)]
      <= E[kappa^sigma] E[Nhat_Gamma-Uhat].             (R13)

This is the inherited association theorem applied to the nonnegative
Jensen gap, which is also covariance-monotone; no passive evolution
assumption is needed for this instantaneous inequality. CFC's two
separated truncated-stable masses give, at the fixed intensity a/2,

    E[kappa^sigma] <= C/(T-t).                         (R14)

The constants in R13--R14 are uniform in H and R. The prior may
depend on H,R and on the DISTRIBUTION of the observer; it is still
independent of the realized future clock, as required by RTO.

Average R11--R12 and use
`E[Nhat_Gamma-Uhat]=F+R Ehat`. This proves R1.

For all passages, first work on a closed positive-age band and finite
physical/variance cutoffs. NFR bounds the positive D_theta reserve;
bounded old tests give the full paired passive currents; CFC has all
fixed inverse covariance moments. Fatou or monotone exhaustion passes
the positive reserves, and the original full stable background is
never deleted. This is the same finite-stage chain-rule scope as RTO.

## 6. PGC gives the exact remaining R/H debit

Set `D=f_0+f_1-H>=0` and `d_0=int D(0)dmu_0`. Complementarity gives
`g_0+g_1=1+ell-[1-exp(-beta D)]`. Therefore

    Ehat=(1-s)(1+ell)+s int[1-exp(-beta D)]dmu
         <= beta[(1+ell)u(t)+int D(t)dmu_t].             (R15)

PGC on the ACTUAL source-feasible law gives

    int D(t)dmu_t <= d_0+int_0^t[C(v)+eta]dv.            (R16)

Define the nonnegative deterministic bound

    M_*(t)=(1+ell)u(t)+d_0+int_0^t[C(v)+eta]dv.

It is bounded on the fixed horizon independently of H,R and the
classical stage whenever the native entrance/source budget is. R1
therefore implies the weaker positive-region clock

    dF >= -gamma F/(T-t) dt
           -(gamma B R/H)(T-t)^(-1)M_*(t)dt
           +(a/4)E P_Gamma dt.                         (R17)

The full linear factor R has NOT disappeared. The positive source
terms in R12 and the decision reserve in R17 remain available for a
sharper native-history argument. Replacing R/H in R17 by C/H, or by
any strictly sublinear function of R divided by H, is not justified.

R17 is consistent with JZF's instantaneous zero-face obstruction:
there its gray height is of order H/R and the debit need not be small.
It is also consistent with NDS's selected-leading-term obstruction;
the present proof never cancels a source-selected negative part by
an unselected identity.

## 7. Research consequence and limitation

The complete current can be bounded with uniform finite relative
exponent and an explicitly retained same-prior decision reserve.
For this observer choice, the remaining quantitative issue may be
stated as controlling the critical term `R Ehat/(T-t)` using genuine
native history and the retained reserves, or obtaining a different
complete estimate with strictly sublinear R loss.

The current result supplies neither improvement. Under GRC36's
guaranteed native negative strip, a merely linear R/H debit still
fails the known closing parameter test. No new coefficient regime,
Hölder estimate, or target counterexample is claimed.
