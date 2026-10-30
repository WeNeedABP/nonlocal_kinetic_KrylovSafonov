# The centered increment estimate for actual terminal Doob weights

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary derivation; independent audit requested.
This repairs the difference between ICE's predictable weights and DTE's
varying terminal Doob weights. The incoming-history term remains explicit.

Inputs: ICE's sub-Gaussian posterior increment mean, EIC's conditional
entropy contraction, EWB's weighted flux, and DTE's chronology telescope.
The old terminal weight is DBP's flag-only `2-W_(t_*)`, so its conditional
bridge posterior is constant and its additional bridge current is zero.

## WIC1. Two populations on one actual bridge

Fix a conditioned common-clock mark q and its actual mixture of incoming
histories j. Write p_(j,u) for SDK's centered increment density and
`a_j(u)=Q_j u`, with c q<=Q_j<=C q. The old incoming weight alpha_j
is constant along the bridge. The recent terminal weight has conditional
endpoint payoff b_j>=0 and current posterior

    h_(j,u)=P_(j,-log u)b_j,
    beta_j=integral b_j p_(j,1),
    I_u=integral dpi(j) integral p_(j,u) h_(j,u)
                                      log(h_(j,u)/beta_j). (WIC1)

The notation includes the dilation in the spatial argument. The zero-
beta components vanish. EIC and homogeneity give

    I_u<=u^(2 kappa) I_1.                                (WIC2)

Observe both populations through the same Gaussian phase covariance S(u),
including their actual incoming phase shifts. Let m,n be the observed
densities with pre-mixture weights alpha_j and h_(j,u), respectively.
Their masses M,N are finite and constant in u, with M>0. Let

    H_pre=integral beta_j log(beta_j/alpha_j)dpi(j)
                                               -N log(N/M).

This is the canonical incoming-HISTORY entropy, not a density assumption
on the incoming phase law. Put r=n/m. Define the observed actual increment
currents D_m,D_n as in ICE, now retaining h_(j,u) in D_n, and set
`K_D=D_n-r D_m`.

## WIC2. Separate the within-history shift from the history posterior

Freeze j and an observed phase point z. Under the old component, the
conditional law of Y given z is a bounded tilt of a Gaussian whose
covariance is

    H_*=[(Q_j u)^(-1)I+L_0^T S^(-1)L_0]^(-1)<=C q u I.

The bounded-tilt logarithmic Sobolev comparison therefore gives centered
linear exponential moments with variance constant C q u, uniformly in
j and z. The elementary entropy variational inequality, optimized over
a scalar multiple of any linear functional, implies

    |E_new[Y|j,z]-E_old[Y|j,z]|^2
        <=C q u KL(new Y|j,z || old Y|j,z).               (WIC3)

No Gaussian conditional law for the Stein PROCESS is used here. This
is only Bayes conditioning of its bounded-Gaussian one-time marginal
through the independent Gaussian observation.

Let `F_j(z)=E_old[Y|j,z]`. The increment current difference decomposes as

    K_D=R_within+K_history,
    R_within=integral n_j(z)[E_new(Y|j,z)-F_j(z)]dpi(j),
    K_history=integral n_j(z)F_j(z)dpi(j)-r D_m(z).        (WIC4)

Conditional Jensen, WIC3, and the chain rule for relative entropy give

    integral |R_within|^2/n <=C q u I_u.                 (WIC5)

Indeed, for each j the new conditional-Y entropy after observing z is
the difference between the pre-observation entropy of h_(j,u) and its
observed entropy, both relative to the same constant beta_j. The latter
is nonnegative, so their difference is at most the j contribution to I_u.

For the history part, put
`ell=||L_0^T S^(-1)L_0||` and `zeta=q u min(1,q u ell)`.
ICE4 gives a uniform exponential-square bound for F_j(z) under each
OLD observed component, and ICE6 gives the same bound for D_m/m under
the old observed mixture. Apply the entropy variational inequality to
the first under the NEW JOINT (j,z) law, and to the second under the NEW
observed law. The canonical relative entropy of that joint law is at
most H_pre+I_u, by data processing from the joint (j,Y) law. Hence

    integral |K_history|^2/n <=C zeta[H_pre+I_u+N].        (WIC6)

This step uses the joint entropy, not an unproved pointwise conditional
sub-Gaussian bound after mixing histories. Combining WIC5--6 yields

    integral |K_D|^2/n
      <=C q u min(1,q u ell)[H_pre+N]+C q u I_u.          (WIC7)

The second term is the exact additional obligation created by the
terminal Doob weight. It vanishes when that weight is constant through
the bridge. It will be paid by WIC2 and the genuine DTE telescope.

## WIC3. Weighted Stein flux and the exact entropy sign

Let C_u=Q_j tau_j be the conditional covariance per unit FRACTION u.
For one weighted component f=p_u h_u, EWB and SDK give

    div_v(C_u f)=-(Y/u)f+J_u,
    J_u=p_u C_u grad_v h_u,
    partial_u f=(1/2)div_v^2(C_u f)-div_v J_u
                =-(1/(2u))div_v(Yf)-(1/2)div_v J_u.      (WIC8)

Thus the endpoint-weighted current enters with ONE HALF after the
universal Stein score has been used. This factor is retained below.
The old component has constant h=alpha_j and J=0 by DBP/DTE19.

Take the decreasing observation covariance
`S(u)=S_*+theta q(1-u)L_0 L_0^T`, theta>0. Let J be the observed mixture
of the recent currents from WIC8. For the canonical observed entropy H,

    H'(u)=(1/(2u))integral K_D.grad_v log r
             +(1/2)integral J.grad_v log r
             +(theta q/2)F_v(u),
    F_v=integral n |grad_v log r|^2.                     (WIC9)

The last term has the POSITIVE anti-heat sign. It is an expenditure of
the actual entropy edge, not a negative dissipative term to be dropped.
These formulas first hold with positive Gaussian and entropy
regularizations; WIC7 and the EWB energy justify the stated passages.

Young's inequality, allocating theta q/8 of Fisher to each current,
gives

    (theta q/4)F_v
      <=H'(u)+(C/theta){
           [min(1,q u ell(u))/u](H_pre+N)
                   +I_u/u+(1/q)integral |J|^2/n}.        (WIC10)

## WIC4. The actual terminal-weight corrections telescope globally

EIC pays the current entropy term without a fraction cutoff:

    integral_0^1 I_u du/u <=I_1/(2 kappa).               (WIC11)

EWB's exact conditional energy and the uniform Q_j/q and tau bounds
give, after the mixture perspective,

    (1/q)integral_0^1 integral |J|^2/n du <=C I_1.        (WIC12)

ICE/TEE's full-fraction calculation pays the remaining leverage weight.
Writing `ell_*=||L_0^T S_*^(-1)L_0||` and W_theta for TEE1, integration
of WIC10 gives

    (theta q/4)integral_0^1 F_v du
       <=H(1)-H(0)
          +(C/theta)W_theta(q ell_*)[H_pre+N]
          +[C(1+kappa^(-1))/theta] I_1.                 (WIC13)

Both entropy endpoints remain part of this SAME actual bridge.
For DTE's full terminal cohort/whole family, the conditional I_1 values
over all bridges are nonnegative perspective increments and satisfy

    E sum_all bridges I_1 <=H_path
                   <=N_terminal log(M_terminal/(h N_terminal)). (WIC14)

Therefore every additional current caused by variation of the terminal
Doob weight is paid by ONE O(1+log(1/h)) chronology budget. There is no
per-jump loss, no rare-acceptance normalization, and no insertion of a
physical birth/death term into the wrong intermediate family.

What remains in WIC13 is the incoming-HISTORY term
`W_theta(q ell_*)[H_pre+N]` and the true terminal entropy edge. Direct
stable-clock summation of that history term is still critical in the
physical lag. WIC14 does not telescope H_pre, which can contain already
known cohort information. The fixed-parameter source conversion in TSC
and its derivative norms are therefore not the only remaining issue.
