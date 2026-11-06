# All small-clock noise occupation has the same spatial entropy

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: complete auxiliary candidate, self-checked; whole review requested.

This is an entropy comparison, not a dynamical entropy estimate. It extends
NGE's fixed-annulus, middle-interval entropy comparison to every clock size
0<q<=Q and the entire interval 0<s<q, on the whole observed velocity line.
The stable size-weighted clock law integrates the conditional Gaussian
entropy cost, including its logarithmic singularity at small s. Nothing
below bounds the spatial entropy itself.

Inputs read: complete GCL `actual_graph_completed_clock_lift_20261026.md`,
frozen `9e69ce2157cc3677fbb8d8bc6279f5c324a11623`; NIO
`noise_interval_spatial_occupation_20261026.md`, frozen
`0463684605013f478169c7e77ce8ca2997d985d6`; NGE
`noise_interval_gaussian_equivalence_20261026.md`, frozen
`d930cca9111275abd19c4a2246816a9e77b59b35`. The author originated the
conditional density observation used in NGE. This note uses the same actual
lift and predictable pre-exit Palm convention.

## NRE1. The actual noise measure and its spatial marginal

Work in d=1 with alpha=sigma/2 in (0,1) and

    nu(dq)=c_alpha q^(-1-alpha)dq.

Fix Q>0 and an actual physical stopping rule tau<=T. Suppose every
admitted pre-exit source has |V_(r-)|<=R_0. Let

    mu(dr,dx)=E[1_(r<tau) delta_(X_r)(dx)]dr,
    J_Q=integral_0^Q q nu(dq)
       =c_alpha Q^(1-alpha)/(1-alpha).

At an actual marked event (r,q), condition on the predictable original
physical prestate/history H and its q mark. The exact GCL interpolation is

    Y_s=v+H_(q,s)(B_s),
    H_(q,s)=P_(q-s)T_H,       B_s~N(0,s),       0<s<q,
    H_(q,s)(0)=0,            ell<=H_(q,s)'<=L.             (NRE1.1)

Define the expected noise occupation N_Q by summing, over actual events
with r<=tau and q<=Q, the integral of delta_(r,X_r,Y_s) for 0<s<q.
The full interval belonging to a triggering exit event is included.
This is the predictable pre-exit convention; there is no conditioning
on future survival. The marked compensator and Tonelli give

    projection_(r,x) N_Q=J_Q mu.                          (NRE1.2)

In particular N_Q is finite. Write Nbar_Q=N_Q/J_Q. Its spatial-time
marginal is exactly mu. These are expected measures after Palm averaging,
not a pathwise replacement of noise time by physical time.

## NRE2. Uniform conditional velocity relative entropy

Let gamma(dy)=(2pi)^(-1/2)exp(-y^2/2)dy. For one fixed H,q,s, denote
the law of Y_s by j_(H,q,s)(y)dy. Change of variables in NRE1.1 gives
its differential entropy exactly:

    h(j_(H,q,s))=(1/2)log(2pi e s)
                           +E log H_(q,s)'(B_s).

Oddness of H_(q,s) and the centered Gaussian imply
E H_(q,s)(B_s)=0. Also E H_(q,s)(B_s)^2<=L^2 s. Consequently

    D(j_(H,q,s) || gamma)
      =(1/2)E Y_s^2-1/2-(1/2)log s
                           -E log H_(q,s)'(B_s)
      <=R_0^2/2+L^2s/2-1/2-(1/2)log s-log ell.           (NRE2.1)

The finite Gaussian second moment and the two derivative bounds justify
all entropy integrals. In particular the right side is bounded above by
C(1+|log s|) for 0<s<=Q, with C depending only on ell,L,R_0,Q.

The clock weighting is decisive for this comparison:

    integral_0^Q nu(dq) integral_0^q |log s|ds<infinity.   (NRE2.2)

Indeed the inner integral is at most q(1+|log q|), and
integral_0^Q q(1+|log q|)nu(dq)<infinity because alpha<1.

Disintegrate Nbar_Q=mu(dr,dx) pi_(r,x)(dy). Conditional on (r,x),
the velocity kernel pi is a mixture of the component laws above, with
the same normalized clock weight nu(dq)ds/J_Q and the conditional
original prehistory distribution. Convexity of relative entropy in its
first argument, followed by NRE2.1, proves for mu-almost every (r,x)

    0<=D(pi_(r,x) || gamma)<=C_Q.                         (NRE2.3)

For an explicit admissible constant one may take

    C_Q=R_0^2/2
        +L^2 Q(1-alpha)/[4(2-alpha)]
        -(1/2)log Q+1/[2(1-alpha)]-log ell.              (NRE2.4)

This is the exact normalized integral of the right side of NRE2.1:
the clock average of s is Q(1-alpha)/[2(2-alpha)] and that of
log s is log Q-1/(1-alpha)-1. Alternatively any larger nonnegative
C(1+|log Q|+(1-alpha)^(-1)) is sufficient. NRE2.3 implies that the
displayed admissible C_Q is nonnegative.

No lower clock cutoff or middle-interval restriction is used. The
conditional velocity density need not have a uniform pointwise upper
bound when arbitrarily small clock sizes are included.

## NRE3. Exact entropy chain rule

Restrict the physical age-position variables to any fixed region U of
finite Lebesgue measure, and put lambda_U=1_U dr dx. All measures in
this section have that restriction. For a finite measure m and reference
lambda, use

    Ent_lambda(m)=integral (dm/dlambda)log(dm/dlambda)d lambda,

with value +infinity when m is not absolutely continuous. Its negative
part is integrable when lambda has finite mass. The Gaussian reference
lambda_U tensor gamma also has finite mass.

The disintegration and the usual density chain rule give

    Ent_(lambda_U tensor gamma)(Nbar_Q)
      =Ent_(lambda_U)(mu)
                   +integral_U D(pi_(r,x)||gamma)mu(dr,dx). (NRE3.1)

If mu is singular, both entropies are +infinity, so the equality has the
extended-value meaning rather than an undefined subtraction of infinities.
If mu has a density with infinite entropy, the same conclusion follows
by truncation. In all cases NRE2.3 gives the rigorous two-sided bounds

    Ent_(lambda_U)(mu)
      <=Ent_(lambda_U tensor gamma)(Nbar_Q)
      <=Ent_(lambda_U)(mu)+C_Q mu(U).                    (NRE3.2)

Thus bounded relative entropy of this actual expected NOISE occupation
is equivalent to bounded spatial occupation entropy. The comparison
holds with all q in (0,Q] and all internal ages, and uses no uniform
integrability of the full physical phase-space occupation.

## NRE4. The remaining dynamical obligation

NRE3 is a comparison of observation measures; it does not prove a bound
for either entropy. A dynamical balance typically counts event changes
with the bare intensity nu(dq), whereas N_Q counts internal occupation
with the additional interval length q. Therefore the integrability of
q(1+|log q|)nu(dq) in NRE2 does NOT pay a fixed entropy charge at every
microscopic event: integral_0^Q nu(dq)=infinity.

Any use in a kinetic regularity proof must still derive an actual
stable-clock dynamical bound or a telescoping identity for the entropy
on the left of NRE3.2. Neither NGE nor the present all-clock upgrade
supplies that estimate, and no target conclusion is claimed.

## NRE5. A positive entropy budget inside one frozen interval

The following separate identity uses a scale-dependent reference Gaussian
and a FIXED physical prestate and clock size q. Its derivative is in the
internal Brownian age s, not physical time. Suppress the frozen prestate
label, put

    M_s=H_(q,s)(B_s),
    A_s=H_(q,s)'(B_s),
    a_0=P_q T'(0),
    D_s=D(Law(M_s) || N(0,L^2 s)),       0<s<q.

The heat equation and Ito give dM_s=A_s dB_s and
dA_s=(partial_b H_(q,s)')(B_s)dB_s. Thus A is a bounded martingale
with ell<=A<=L, and E A_s^2 is nondecreasing. Change of variables gives

    D_s=log L-E log A_s+E M_s^2/(2L^2s)-1/2,
    0<=D_s<=log(L/ell).                                   (NRE5.1)

Since E M_s^2=integral_0^s E A_u^2 du, differentiation on compact
subintervals of (0,q) yields the exact nonnegative production rate

    D_s'=(1/2)E[|(partial_b H_(q,s)')(B_s)/A_s|^2]
       +[E A_s^2-s^(-1) integral_0^s E A_u^2du]/(2L^2s)
       >=0.                                               (NRE5.2)

The first term follows from Ito for log A; the second is nonnegative
by the martingale second-moment monotonicity just noted. As s decreases
to zero, smoothness of P_q T and boundedness of A give

    D_0=log(L/a_0)+a_0^2/(2L^2)-1/2.

As s increases to q, A_s converges to T'(B_q) almost surely and in L2,
where the almost-everywhere derivative is used. The strict derivative
bounds and dominated convergence give the finite endpoint entropy D_q.
Consequently monotone integration of NRE5.2 proves

    integral_0^q D_s' ds=D_q-D_0<=log(L/ell).              (NRE5.3)

In the original marked process, D_s and its derivative in these formulas
are conditional quantities for the frozen prestate and q. Therefore Palm
averaging gives the two genuine size-weighted bounds

    E sum_(r<=tau,q<=Q) integral_0^q D_s ds
                         <=J_Q mu(total) log(L/ell),
    E sum_(r<=tau,q<=Q) q integral_0^q D_s' ds
                         <=J_Q mu(total) log(L/ell).      (NRE5.4)

For a nonzero source velocity, translating both laws replaces the
reference by N(v,L^2s) and leaves D_s unchanged. That component-dependent
reference differs from the fixed gamma used in NRE2--3.

This identity controls variation WITHIN one frozen tail map. It does not
control covariance between different frozen prestates. For example,
T_H(z)=c(H)z gives A_s=c(H) and D_s'=0 for every individual source,
while mixing sources with different c(H) can retain a nonzero
coefficient/color covariance. NRE5 therefore does not absorb FCE's
coefficient/color Hessian term. Moreover NRE5.4 has the extra size weight
q; it cannot be substituted for a bare-event entropy balance. The
dynamical obligation in NRE4 remains unchanged.
