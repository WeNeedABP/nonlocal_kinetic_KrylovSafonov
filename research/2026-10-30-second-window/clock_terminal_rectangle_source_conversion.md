# The two-time terminal family and its incoming/receiving source conversion

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete weak identity and fixed-parameter diagonal trace;
independent audit requested. The spatial entropy-current estimate remains open.

This supplies the exact physical-time conversion required by DTE's
terminal Doob families. It proves a small-strip martingale bound for
the future-birth remainder, retains the jump cross term, and identifies
the receiving source on the diagonal. It does not commute a spatial
observation limit with a terminal-strip limit.

## TSC1. Actual finite birth process and ordinary physical filtration

Use DBP's clock-truncated actual law, independent A/B flags, whole weight
W, and fixed transverse accepted births. In this note F_s denotes the
ORDINARY progressive physical history, including marks and flags already
revealed, but not the complete future clock. Let

    C_t=sum_(accepted births r<=t) b_r,
    a_t dt=the predictable compensator of dC_t,
    0<=a_t<=a_max=lambda_A/2.                              (TSC1)

The accepted weight b_r already includes W_(r-)/2. The scalar a_t is
supported where the departure base is in E and incoming |V|<=B. The
compensated process `M^C=C-integral a_t dt` is square integrable on
every finite horizon. The physical discounted weight obeys

    dZ_h(t)=-(Z_h(t)/h)dt+(1/h)dC_t.                       (TSC2)

For s<t define the actual terminal Doob variable and weighted state law

    B_s^t=E[Z_h(t)|F_s],
    n_s^t=E[B_s^t delta_(Z_s)]=E[Z_h(t)delta_(Z_s)],       (TSC3)

where Z_s=(X_s,V_s). At s=t, this is the physical n_h(t). Averaging
DTE's full-clock-conditioned endpoint measures gives exactly TSC3.
Its physical Doob currents need not coincide term by term with currents
obtained before that clock averaging; the measure identity is exact.

## TSC2. Exact future-birth remainder and its terminal derivative

Solving TSC2 and taking conditional expectations gives

    B_s^t=e^(-(t-s)/h) Z_h(s)+R_s^t,
    R_s^t=(1/h)E[integral_s^t e^(-(t-r)/h) a_r dr |F_s],
    0<=R_s^t<=a_max(1-e^(-(t-s)/h)).                       (TSC4)

Consequently the TWO-TIME STATE FAMILY has the exact decomposition

    n_s^t=e^(-(t-s)/h)n_h(s)+Rho_s^t,
    Rho_s^t=E[R_s^t delta_(Z_s)]
               <=a_max(1-e^(-(t-s)/h))rho_s,             (TSC5)

where rho_s is the original state probability. At fixed s its derivative
in the terminal parameter exists weakly for almost every t>s and is

    partial_t n_s^t=-(1/h)n_s^t+(1/h)A_s^t,
    A_s^t=E[a_t delta_(Z_s)],       A_s^t<=a_max rho_s.     (TSC6)

This is a projected future INCOMING rate, not the transverse receiving
source at time t. TSC6 follows by differentiating the integrable scalar
conditional Duhamel formula, with bounded a_t; no derivative of the
rough row or of the acceptance set is taken.

The filtration distinction is essential. Conditional on the FULL clock,
the corresponding bound is instead

    R_s^(t,clock)
      <=(pi_A/(2h)) sum_(s<r_j<=t, q_j in I_A)
                                      e^(-(t-r_j)/h).     (TSC7)

Its expectation is at most the bound in TSC4, but it is not uniformly
bounded over clock configurations. A Gaussian covariance depending on
that same future clock may be correlated with TSC7. Therefore TSC5
cannot simply be inserted pointwise into a clock-dependent rectangle.

## TSC3. The incoming source is dominated and its positive entropy is paid

Define the predictable incoming source and actual receiver by

    S_in(dt,dz)=dt E[a_t delta_(Z_t)(dz)],
    S_tr(dt,dz')=E sum_(accepted births r)
                                      b_r delta_(r,Z_r)(dt,dz').

The second formula is read as its compensator measure. They have the
same total mass. For every bounded smooth test phi,

    (S_tr-S_in)(phi)
       =E sum_(accepted births r) b_r
                              [phi(r,Z_r)-phi(r,Z_(r-))]. (TSC8)

The incoming source is supported over E and satisfies

    S_in <=a_max 1_E dt mu_t.                            (TSC9)

At the ONE fixed Gaussian velocity observation R used in DLG, this
domination survives, because E is a base set. Write m,n for the old
and physical recent observed measures and r=n/m. For every 0<theta<1,

    integral (G_R*S_in) log_+r
       <=(a_max/theta) integral_E m r^theta
       <=C [N_h(E)]^theta <=C h^theta.                   (TSC10)

The whole mass is finite and the last step is DBP/TSE escape. Thus
the INCOMING positive entropy source is also paid at the physical
predictable prior. Transversality was needed to prove that escape; it
is not needed a second time to estimate this already dominated source.

TSC10 does not apply to an A-Palm interior population already augmented
by the fresh birth. That population has a different ratio. DBP's
disjoint B probes and DTE's retained entropy increments prevent that
fresh-birth ratio from being silently substituted here.

## TSC4. A small-strip martingale bound for the future-birth remainder

Fix the terminal t and regard s->R_s^t as a physical-time process for
s<t. From TSC2--4,

    dR_s^t=dM_s^(R,t)-(1/h)e^(-(t-s)/h)a_s ds,
    dM_s^(R,t)=dB_s^t-(1/h)e^(-(t-s)/h)dM_s^C.            (TSC11)

This is a square-integrable martingale plus the displayed finite drift,
and R_t^t=0. For 0<epsilon<=min(h,t), apply the jump Ito formula to
(R_s^t)^2 on [t-epsilon,t]. Using TSC4 and dropping the nonpositive
initial square gives

    E[<M^(R,t)>_t-<M^(R,t)>_(t-epsilon)]
       <=(2/h)E integral_(t-epsilon)^t
                    e^(-(t-s)/h)a_s R_(s-)^t ds
       <=a_max^2 epsilon^2/h^2.                          (TSC12)

This is an actual quantitative gain near the terminal diagonal. It
does not use smoothness of the row, the carrier E, or the receiver.
The bound uses the deterministic base-channel rate before acceptance.

## TSC5. Exact physical Doob cross current and its weak diagonal limit

For phi in C_c^1(time; C_c^2(phase)), write its actual state martingale as

    d phi(s,Z_s)=(partial_s+v.grad_x+L_s)phi(s,Z_s)ds
                                                        +dM_s^phi.

The actual stable upper bound gives
`d E<M^phi>_s <=K_phi ds`, with K_phi finite: squared increments are
bounded by C_phi min(|w|^2,1). No density or derivative of the row enters.

The product formula for B_s^t phi(s,Z_s) identifies the physical
two-time weak evolution as

    d_s n_s^t(phi_s)
      =E[B_s^t (partial_s+v.grad_x+L_s)phi(s,Z_s)]ds
                                          +d E<B^t,M^phi>_s. (TSC13)

The last measure is absolutely continuous in ds by Kunita--Watanabe,
since <M^phi> has a bounded ds density. Call its density Gamma_s^t(phi).
It cannot be omitted: the terminal weight changes at the same physical
jumps as the state.

TSC11 gives the exact decomposition

    d E<B^t,M^phi>_s
      =(1/h)e^(-(t-s)/h)d E<M^C,M^phi>_s
                                  +d E<M^(R,t),M^phi>_s. (TSC14)

The first term is the actual birth cross term:

    d E<M^C,M^phi>_s=(S_tr-S_in)(ds,phi_s).               (TSC15)

For the second, Cauchy--Schwarz for brackets and TSC12 imply

    E Var_(t-epsilon,t)<M^(R,t),M^phi>
       <=a_max sqrt(K_phi) epsilon^(3/2)/h.              (TSC16)

Here Var denotes total variation of the covariation measure. Hence its
average over the terminal strip, divided by epsilon, tends to zero
at rate at most `C_phi sqrt(epsilon)/h`, for fixed h and test phi.

For any continuous compact terminal-time test chi supported away from
zero, TSC14--16 and bounded-time Lebesgue differentiation yield

    lim_(epsilon->0) (1/epsilon) integral chi(t)
                      integral_(t-epsilon)^t Gamma_s^t(phi) ds dt
          =(1/h) integral chi(s)(S_tr-S_in)(ds,phi_s).     (TSC17)

Equivalently one may first use fixed epsilon and then the displayed
O(sqrt(epsilon)/h) error, followed by ordinary approximate-identity
convergence of the finite birth-source measure. The source is dt-
absolutely continuous with bounded total rate, so this passage has no
unpaid singular physical-time trace.

TSC6 contributes the incoming rate S_in/h on the diagonal, and TSC17
contributes (S_tr-S_in)/h. Their sum is the correct RECEIVING source
S_tr/h. Together with -n_h/h this recovers the physical recent source/
death balance. Keeping only TSC6 would produce the wrong source.

## TSC6. The whole denominator has an explicit parallel conversion

For the whole terminal weight G_t=2-W_t, independent Poisson flags give
in the ordinary physical filtration

    E[G_t|F_s]=2-c(s,t)W_s,
    c(s,t)=exp(-lambda_A(t-s)/2).                         (TSC18)

Thus its two-time state family is
`m_s^t=2rho_s-c(s,t)rho_s^W`, where rho_s^W=E[W_s delta_(Z_s)].
At fixed s,

    partial_t m_s^t=(lambda_A/2)c(s,t)rho_s^W.            (TSC19)

Its s-Doob martingale has differential

    dE[G_t|F_s]=(c(s,t)W_(s-)/2)(dN_A(s)-lambda_A ds).

Therefore its physical jump cross current is exactly

    c(s,t)(S_all-S_all,in),
    S_all,in(ds,dz)=(lambda_A/2)rho_s^W(dz)ds.            (TSC20)

On the diagonal TSC19 adds S_all,in and TSC20 adds the receiving-minus-
incoming difference. The actual positive whole source S_all is restored.
In a relative entropy calculation its receiver contribution retains
the favorable sign from DLG; it is not replaced by an unrelated sink.

This is consistent with DTE19's ZERO old bridge drift after full-clock
conditioning. The two descriptions condition on different information:
the physical one also changes the law of future clock events under the
terminal weight. Identifying their currents term by term before the
clock/Palm conversion would be incorrect.

## TSC7. What the conversion does and does not settle

The two-time family is now connected to the physical discounted cohort
by explicit equations. The future-birth remainder is bounded in the
ordinary physical filtration; its martingale energy in the last epsilon
time strip is O(epsilon^2/h^2); the diagonal jump cross current is the
receiving-minus-incoming source; and both incoming and receiving positive
source logarithms have paid physical budgets.

The strip error depends on K_phi. For entropy tests constructed using
positive base Gaussian smoothing and positive ratio regularization,
one first fixes those parameters and phase cutoffs; the tests then
have finite K_phi. TSC17 can be used at that fixed stage. It supplies
no estimate uniform as the base smoothing vanishes and does not permit
reversing that ordered limit.

In particular the exact signed mixed-current bound in DLG is still
missing. One must connect the clock-conditioned covariance rectangle
and its true terminal edge to this physical diagonal, with the positive
anti-heat Fisher sign and the centered-increment history term from ICE
retained. The identities here remove a source-conversion ambiguity;
they do not pay the remaining spatial trace by themselves.
