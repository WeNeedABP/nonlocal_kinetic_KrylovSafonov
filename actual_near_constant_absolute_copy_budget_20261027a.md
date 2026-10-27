# An actual near-constant population has a vanishing absolute copied-current budget

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate, self-checked; independent reconstruction
requested. This is a whole-space actual-evolution theorem under an explicit
existing-process hypothesis. The target's local stopping and, crucially, the
mixed initial-label reveal defect are not removed by this result.

Inputs: OSC, `one_sided_stable_copy_energy_geometry_20261027a.md`,
`b77583fcec43a4c5ca078b037d7c12a7cb680c72`; ISS,
`stable_copy_interval_score_source_check_20261027a.md`,
`b9622a2d549f9a27696336b54724d206522d3da1`; and OVP,
`one_sided_copy_variance_positive_budget_20261027a.md`,
`e4f0de4e9947037b93633c58d9debc308041b9d6`.
The live-color calculation and its readout-energy bound were separately
derived by `/root/actual_evolution`; the proof below gives the identities
and estimates it uses. The initial-branch limitation is also identified
by the exact earlier ARE identity, which was read in full.

## NCA1. Actual law, color, and quantitative conclusion

Let Z_t=(X_t,V_t), 0<=t<=T, be an existing conservative kinetic jump
process on all phase space. Its transport is X'=V and its velocity kernel
K(t,z,w) is increment-even with

    lambda |w|^(-d-sigma)<=K(t,z,w)<=Lambda |w|^(-d-sigma),
    0<sigma<2.

There is no continuous velocity martingale part or symmetric-truncation
drift. Let F(t,z) in [0,1] be a bounded classical color for which the usual
Itô identity holds with

    (partial_t+v.dot.grad_x+L_K)F=g.

Assume G=E integral_0^T |g(t,Z_t)|dt is finite. Fix i in {0,1} and put

    delta_0=E|F(0,Z_0)-i|,      delta=delta_0+G,
    0<delta<=1/4.

For every t, assume the SAME global equal-time kinetic Holder modulus

    |F(t,x,v)-F(t,y,w)|
       <=H_c (|v-w|+|x-y|^(1/(1+sigma)))^eta,
    0<eta<=eta_0<min(1,sigma/2).

No compact support, density, or moment assumption on the actual phase
law is imposed. The whole-space color/modulus and the existence/Itô
hypotheses are real assumptions; they are not automatic conclusions for
the local target.

Choose OSC's reflected copy with R=2 and plateau A=lambda/2, in the
normalization whose vertical Levy density is |w|^(-d-sigma). Thus
K_res=K-A|w|^(-d-sigma) retains a strictly positive lower bound.
At physical time t use the ACTUAL prior Law(Z_t), current color F(t,.),
and its old posterior under this copy. Let T_(q,theta)(t,h) be the
Gaussian directional passive current for K_res. Its sum over q,theta
is the original physical passive current T_res(t,h).

For every fixed upper copied horizon H>0, set

    gamma=sigma/(2d+3sigma+2),
    L_delta=[1+log_+(H_c H^(eta/sigma)/sqrt(delta))]/eta.

Then

    Eint:=integral_0^T dt integral_0^H dh
                integral nu(dq)dtheta |T_(q,theta)(t,h)|

is finite and satisfies

    Eint <= C {T delta [1+L_delta^(1-gamma)]
                         +(H+T)delta+sqrt(H T delta)}.       (NCA1.1)

The constants depend on the fixed structural kernel/copy parameters and
eta_0, not on the initial law or its concentration. The same estimate
holds with |T_res| in place of the integral of channelwise absolute
values. All current sizes and arbitrarily small copied horizons remain.

In particular, for fixed H,T,H_c, if delta<=C_0 alpha and eta>=c_0 alpha,
then

    Eint <=C[alpha^gamma log(e/alpha)^(1-gamma)+sqrt(alpha)]
                                                           ->0.      (NCA1.2)

This is an actual absolute-current conclusion for ONE near-constant
population. It is stronger than a cancellation-only signed statement.

## NCA2. Original source and energy control, before adding a copy

The bounded color and its source give the martingale identity

    E F(t,Z_t)=E F(0,Z_0)+E integral_0^t g(s,Z_s)ds.

Apply this either to F when i=0 or to 1-F when i=1. Nonnegativity yields

    sup_(0<=t<=T) E|F(t,Z_t)-i|<=delta,
    V_t:=Var(F(t,Z_t))<=delta.                            (NCA2.1)

Apply Itô to the square of the same nonnegative color. Its jump
quadratic variation is Gamma_K F. Since its terminal square is bounded
by its terminal value and its initial square is nonnegative,

    A_F:=E integral_0^T Gamma_K F(t,Z_t)dt
                            <=delta+2G<=3delta.          (NCA2.2)

One may first stop the bounded-color martingale identities at an
integrable localization sequence and then pass by the source integrability
and monotone convergence for Gamma. This step does not alter the law used
in any subsequent prior.

## NCA3. Positive currents on a finite horizon need no compact prior

For a fixed physical time define the centered posterior information E_c(h),
its risk R_c(h)=V_t-E_c(h), and e_c(h)=E_c(h/2)-E_c(h)>=0.
The OSC channel is a genuine increasing-noise family. Its dyadic telescope
always gives

    integral_0^infinity e_c(h)dh/h <=(log2)V_t.           (NCA3.1)

Equality at infinity is unnecessary. The small-h endpoint follows from
the global Holder comparison estimator; monotonicity bounds the other
endpoint between zero and V_t for any prior.

The local OVP proof gives

    integral nu(dq)dtheta [T_(q,theta)(t,h)]_+
                <=C h^(-1) R_c(h)^(1-gamma)e_c(h)^gamma. (NCA3.2)

It uses the pointwise copy and band estimates, not compactness. Also

    R_c(h)<=min(V_t,C H_c^2 h^(2eta/sigma)).             (NCA3.3)

Integrating (NCA3.3) on (0,H) with dh/h and then applying Holder with
(NCA3.1) proves

    integral_0^H dh integral nu dtheta T_+
       <=C V_t {1+[(1+log_+(H_c H^(eta/sigma)/sqrt(V_t)))
                                                /eta]^(1-gamma)}.

The function of V_t on the right is bounded, up to a structural constant,
by its value at delta for V_t<=delta. Integrating physical time therefore
bounds the complete positive current by

    C T delta[1+L_delta^(1-gamma)].                     (NCA3.4)

Only the extension to h=infinity would require the compact-prior coarse
estimate from OVP. No such tail is used here.

## NCA4. Exact live-color balance and the positive reference remainder

Let p=k_h*mu_t, q=k_h*(F mu_t), m=q/p and use UNcentered information

    E_u(t,h)=integral q^2/p.

Let D_S(t,h) be its weighted symmetric difference energy for S_h=partial_h N_h.
For the fixed current law/color,

    partial_h E_u=-D_S.

OSC's reflected compatibility and the actual product rule give

    partial_t E_u=T_res-D_ref+2 C_K+2 S_g,              (NCA4.1)

where D_ref=D_(B_h^-)-D_S, and

    C_K=E_mu integral K(z,w) Delta_w F(z)
                  E_G[m(z+(0,w)+G)-m(z+G)]dw,
    S_g=E_mu[g(z) E_G m(z+G)].

The vertical atom A in the copy cancels exactly the same additive part
of K. The physical cross term still uses the FULL original K, as it must.
For R=2, OSC's ratio 1+1/u on 1<=u<=2 gives the two-sided comparison

    (1/2)D_S<=D_ref<=D_S.                              (NCA4.2)

This includes the upper bound needed for the present near-constant result.
Integrating at a fixed t gives

    0<=integral_0^H D_ref dh
       <=E_u(t,0)-E_u(t,H)<=V_t<=delta.                (NCA4.3)

The last inequality is conditional variance, without a density assumption.

For clarity, the live product rule may be checked against any smooth
observation test. Differentiating E[F(t,Z_t)phi(Z_t)] gives its generator
acting on phi with attached old F, the source g phi, and
integral K Delta F Delta phi. Convolution supplies the displayed cross
term. The perspective derivative contributes 2m for the colored law
and -m^2 for the total law, yielding exactly T_res, 2C_K and 2S_g.
The copied compatibility contributes its symmetric Dirichlet energy.
No transported color has been treated as a conserved initial label.

## NCA5. The live cross and source have an integrable zero-h endpoint

ISS gives a bounded total-copy score and a local likelihood comparison.
For a [0,1]-valued posterior these imply

    integral p(o) integral |m(o+(0,w))-m(o)|^2
                                 |w|^(-d-sigma)dw do <=C/h.

Indeed for |w|<=h^(1/sigma), the posterior gradient is bounded by
C h^(-1/sigma), and its squared gradient integrates against a probability
law. The local shift ratio is bounded on this range. The stable truncated
second moment costs h^((2-sigma)/sigma). For larger w use |Delta m|<=1
and the stable tail. Both contributions are C/h.

Cauchy--Schwarz under the actual hidden state, jump, and independent copy
law consequently gives

    |C_K(t,h)|<=C h^(-1/2)
                  [E Gamma_K F(t,Z_t)]^(1/2).

The factor h^(-1/2) is integrable at zero. Thus

    integral_0^T integral_0^H |C_K| dhdt
                    <=C sqrt(H T A_F)<=C sqrt(H T delta),
    integral_0^T integral_0^H |S_g| dhdt<=H G.          (NCA5.1)

The copy is independent only conditionally on the true hidden phase;
K may be arbitrarily measurable in that phase throughout this argument.

## NCA6. Signed budget, then the full absolute budget

Conditional expectation and (NCA2.1) imply for every h

    |E_u(t,h)-i|<=2delta.

Consequently the two physical-time edges of the finite rectangle obey

    |integral_0^H [E_u(T,h)-E_u(0,h)]dh|<=4H delta.

Integrate (NCA4.1), retain all these edges, and use (NCA4.3) and (NCA5.1).
This gives

    |integral_0^T integral_0^H T_res dhdt|
           <=C[(H+T)delta+sqrt(H T delta)].             (NCA6.1)

To justify the zero-h endpoint, first work on h_0<h<H. All copy
likelihoods there are smooth, with relative first/second derivatives.
Spatial cutoffs with |v|<=2N and |x|<=2N^2 have transport derivative
bounded by C/N, so the transport edge vanishes without a first phase
moment. The nonnegative reference energy is bounded by (NCA4.3); the
cross/source terms by (NCA5.1). The physical-time edges converge by
bounded convergence as h_0 decreases to zero. Thus the signed integral
has the displayed finite limit.

At a fixed h>0 the current-channel integral is absolutely finite: its
small-q centered bound uses the copy's second derivative and is O(q),
while the large-q bound is constant. On positive-h rectangles, Fubini
therefore identifies its signed sum with T_res. The uniform positive
bound (NCA3.4), together with (NCA6.1) and

    |a|=2a_+-a,

gives a uniform bound for the integral of the channelwise absolute values.
Monotone convergence as h_0 decreases to zero proves (NCA1.1), including
absolute convergence of every retained current-size channel sum. The
case delta=0 follows by the same bounds or directly: the color equals
its endpoint along the law, all its currents and original energy vanish.

## NCA7. What has and has not been closed

This theorem removes the microscopic copied-horizon gap for the absolute
current of a near-constant ACTUAL whole-space population with the stated
global color modulus. Its prior may be arbitrarily concentrated and vary
in time. No initial phase density or finite support was smuggled into it.

It does not bound the mixed current of two populations with opposite
endpoint colors. That mixture has variance of order one. Revealing the
initial population label changes the posterior information, and its
physical current/rectangle boundary survives even when the individual
currents vanish. The exact ARE cancellation remains applicable in this
new observation setting, with the copy's reference dissipation also
retained. An estimate of that mixed reveal term, or an independent
projected receiver-overlap theorem, is still required for the target.

For the original local equation one must additionally produce the stated
whole-space colored evolution or retain its actual killing/exit terms.
This note does neither by fiat. A finite-domain stopping probability is
not automatically proportional to delta, so its entropy contribution
cannot be silently inserted into (NCA1.1) as another O(delta) term.
