# A sharp tempered-copy bound and a same-prior live-to-bit current transfer

Date: 2026-11-13. Author: /root/current_bound.
Abbreviation: TGL.
Status: new kernel and passive-current estimates; independent audit requested.
The native heterogeneous-current upper bound is still open.

TBC supplies first and second relative scores and an L1 generator bound.
Keeping the actual two-scale tail of its Levy density yields a stronger
POINTWISE absolute generator estimate. It then controls all predictor
refits when the incoming live field is replaced by its immutable bit in
the SMALL-MARK residual current. The entire natural tail is paid separately
with its genuine positive-row receiving debit.

## TGL1. Sharper two-scale density of the existing TBC copy

Use the EXACT independent TBC noise, with m=d+sigma, 0<sigma<2,

    W_tau=int_0^tau r dS_r,
    Levy(S)=A0 ell(w)|w|^(-m)dw,
    ell(w)=<w>^(-m),
    a_tau=tau^(1+1/sigma),     e=tau^(1/sigma).

Let khat_tau(z)=a_tau^d k_tau(a_tau z). TBC3 gives its Levy density

    n_tau(z)=A0 |z|^(-m) int_0^1
                       t^sigma <e z/t>^(-m)dt.

For every a>=0,

    int_0^1 t^sigma <a/t>^(-m)dt comparable to <a>^(-m). (TGL1)

For a<=1 restrict the lower bound to t in [1/2,1] and use the
trivial upper bound. For a>=1 the integrand is comparable to
a^(-m)t^(sigma+m), and integration gives the assertion. Constants
depend only on d,sigma and the fixed amplitude A0. Consequently

    n_tau(z) comparable to |z|^(-m)<e z>^(-m).       (TGL2)

Define

    p_e(z)=<z>^(-m)<e z>^(-m),       0<e<=1.

Its mass is bounded above and below uniformly. It is radial decreasing
and has the uniform doubling bound p_e(z/2)<=2^(2m)p_e(z).
Splitting the convolution integral into |y|>=|z|/2 and
|z-y|>=|z|/2 therefore proves

    p_e*p_e(z)<=C p_e(z).                            (TGL3)

Keep TBC7's ACTUAL positive decomposition n_tau=f_tau+b_tau.
On |z|>=2, f_tau=n_tau; on |z|<=2 its smooth construction is bounded
above and below by positive constants. Hence

    f_tau comparable to p_e,
    lambda_tau=int f_tau comparable to 1,
    rho_tau=f_tau/lambda_tau comparable to p_e.       (TGL4)

TBC10 supplies the uniform exponential bound for the bounded-jump
density q_tau, and TBC proves that q_tau puts a fixed positive mass
in a fixed ball. Since p_e>=<z>^(-2m), it follows that q_tau<=C p_e.
Uniform polynomial translation comparison of p_e, together with
that fixed mass ball, gives

    q_tau*rho_tau>=c p_e.

By TGL3, rho_tau^{*n}<=C^n p_e and
q_tau*rho_tau^{*n}<=C^(n+1)p_e. Sum the same Poisson expansion
as TBC11. Its factorial denominators and uniformly bounded
lambda_tau give

    c p_e(z)<=khat_tau(z)<=C p_e(z),      0<tau<=1.    (TGL5)

This uses the unchanged TBC probability kernel. No new reference
law or Gaussian noise is substituted.

## TGL2. Pointwise absolute paired-generator estimates

TBC6 and TGL5 imply, for |r|<=1,

    |delta_r^2 khat_tau(z)|<=C |r|^2 khat_tau(z),
    |khat_tau(z+r)-khat_tau(z)|
                              <=C |r| khat_tau(z).   (TGL6)

Indeed integrate its first/second relative derivative along the
bounded segment; TGL5 supplies a uniform bounded-shift comparison.
For |r|>1 use the trivial sum of nonnegative shifted densities.
The scaled physical measure is

    ell(w)|w|^(-m)dw
       =tau^(-1)|r|^(-m)<e r>^(-m)dr,       w=e r.

For |r|>1 its last density is at most C p_e(r). The convolution
bound TGL3 and TGL5 then control all shifted large-r terms.
After rescaling, one obtains the full-mark pointwise estimate

    int ell(w)|delta_(tau w)^2 k_tau(y)|nu(dw)
                            <=C k_tau(y)/tau.       (TGL7)

There is also the precise small odd-part bound

    int_{|w|<=1}|w| |k_tau(y+tau w)-k_tau(y)|nu(dw)
                            <=C k_tau(y)/tau.       (TGL8)

For |r|<=1 use |w|=e|r| and TGL6, obtaining an integrable
e|r|^2 factor. For 1<|r|<=1/e, use |w|<=1 and
<e r>^(-m)>=2^(-m/2), so the same p_e convolution argument applies.
All constants are structural at fixed TBC amplitude.

TGL7 is an ABSOLUTE second-difference estimate, stronger than
a signed relative time-derivative bound. TGL8 retains the natural
row's true odd first-difference action.

## TGL3. A pointwise small-mark sender bound for every latent label

Let a finite actual prior carry a phase, an incoming residual row
rho_omega(w), and any bounded or integrable scalar label H_omega
independent of the mark variable w. Assume, on |w|<=1,

    |rho_omega^e(w)|<=C0,
    |rho_omega^o(w)|<=C0|w|.

Let U=X+tau V and set

    P_H(y)=E[H k_tau(y-U)],
    A_H(y)=E[H PV int_{|w|<=1}rho_omega(w)
                 (k_tau(y-U-tau w)-k_tau(y-U))nu(dw)].

Even pairing gives a second difference for rho^e; odd pairing
gives the difference between the two opposite translates with its
extra |w| factor. Since ell is bounded below on the unit ball,
TGL7--8 yield the pointwise bound

    |A_H(y)|<=C P_|H|(y)/tau.                       (TGL9)

The natural residual from FRR14 is eligible:

    rho_omega(w)=Q_nat(omega,w)-(A0+a_*/2)ell(w).

Its small even/odd bounds were proved in GSR/TBC and FRR.
The raw symmetric-PV generator already contains its compensated
odd drift; TGL9 does not set that drift to zero or count it twice.

The same estimate applies fiberwise in the original observed birth
coordinate. No normalization by a cohort or fiber mass is used.

## TGL4. Complete posterior-refit continuity of the small-mark current

On the SAME prior and same physical row, take two labels F,J in [0,1].
Put P=P_1, u_F=P_F/P, u_J=P_J/P, and
e(y)=P_|F-J|(y)/P(y). Then

    |u_F-u_J|<=e.

The passive small-mark Brier information current is exactly

    T^small(F)=int [2u_F A_F-u_F^2 A_1]dy.           (TGL10)

In particular it uses the incoming field label and its OWN posterior.
It is not evaluated at the other label's predictor.

Subtract the two formulas without dropping any refit:

    T^small(F)-T^small(J)
      =2int u_F A_(F-J)
       +2int (u_F-u_J)A_J
       -int (u_F^2-u_J^2)A_1.

Using TGL9, |u_F|,|u_J|<=1 and
|u_F^2-u_J^2|<=2e gives

    |T^small(F)-T^small(J)|
                    <=C E|F-J|/tau.                 (TGL11)

This holds for the same finite weighted actual prior. The generator
and its entire mark dependence remain unchanged when the label is
changed. The proof does not differentiate either label in physical
time and does not remove the separate live-field jump cross.

## TGL5. Actual retained-half native residual, including the full tail

Use exactly LFB's live residual H_B^F after CGD has paid the physical
live-field cross and retained half the structural common square.
FRR15 identifies it with the passive current of the positive full row

    rho=Q_nat-(A0+a_*/2)ell.

It has a uniform total rate on |w|>1, by GSR/FRR. For any live
label F in [0,1], the entire finite-tail action is

    T^tail(F)=E int_{|w|>1}rho(w) {
       (F-u_F(O))^2-(F-u_F(O+tau w))^2 }nu(dw).

Keeping the actual receiving square gives the one-sided bound

    T^tail(F)<=C E[(F-u_F(O))^2]<=C B^F.             (TGL12)

Thus every large natural mark remains accounted for; it is paid with
a structural Brier clock. Neither a false global stable upper bound
nor a receiver-to-ordinary trace substitution is used.

Let I be the original immutable bit, on the SAME native population.
Use TGL11 only for the small-mark part. The resulting rigorous transfer is

    H_B^F(tau)
       <=T_rho^small(I)(tau)+C B^F(tau)
                           +(C/tau)E|F-I|.          (TGL13)

The row in T_rho^small(I) is still the actual selected physical row
and natural multiplier, not a row selected from I. Its common
subtraction is still exactly A0+a_*/2. It retains the full small-mark
heterogeneity, odd part and negative square. No upper estimate for
that remaining bit current is asserted.

TGL13 does not compare the TWO FULL currents in absolute value:
a large negative receiving debit in one of their tails cannot be
silently transplanted to the other. The full live tail is instead
paid by the one-sided actual identity TGL12.

## TGL6. The replacement error fits the existing GAC floor

LFB2 gives for this fixed h0 actual cohort

    int_0^A E_(Xi_h0(c))|F_c-I| dc<=C alpha

after the prescribed classical/true-exit passage. Let G(z) be the
chosen GAC amplification and tau_min=exp(-Z). Tonelli and
c=L-tau, on the common bounded physical strip, give

    int_L int_(tau_min)^(min(tau0,L))
        G(log(1/tau)) E|F_(L-tau)-I| d tau/tau
          <=C alpha int_(z0)^Z G(z)dz.              (TGL14)

The remaining compact tau interval costs C alpha. In particular
GAC's actual choice Z<=alpha^(-1/2), G(Z)<=alpha^(-1/4) yields

    weighted replacement error
       <=C alpha[1+Z G(Z)]<=C alpha^(1/4).           (TGL15)

So this specific extra error satisfies GAC9 on its already chosen
minimum floor. Every positive floor is fixed before the original
classical/inner-cutoff/exit errors are removed; TGL9--11 have finite
constants there, and no rate for that classical limit is assumed.

The term C B^F from TGL12 is absorbed in the allowed finite clock.
If a candidate estimate for T_rho^small(I) is expressed in terms
of B^I, then replacing B^I by B^F produces its additional explicitly
weighted fidelity term. For the GAC Gamma clock alone that term is
at most C alpha[G(Z)-1], since -d_tau mathcal G=Gamma mathcal G.
An arbitrary additional rough A-clock requires its own payment;
no product of that clock with fidelity is bounded here merely by
its horizon tightness.

## TGL7. Exact outcome and continuation

The established result is a sharper estimate for the already used
TBC copy and a legal quantitative field-to-bit replacement in the
remaining SMALL-MARK native current. It includes every posterior
refit, preserves the same law and birth/source coordinates, and
pays the full live tail rather than deleting it.

BSC already has its own immutable-bit current identity; this note
does not claim that identity as new. The new bridge is TGL11--15,
which permits a current estimate exploiting the immutable classifier
to be returned to the actual live-field residual with a correctly
weighted vanishing error on GAC's floor.

The next mathematical task is still a signed estimate for
T_rho^small(I), using the original PDE/native chronology and the
retained negative square. The generic C B/tau bound remains
nonclosing. The sharp kernel bound by itself does not improve
that critical clock.

Frozen sources checked:

- TBC, research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- GSR, research/2026-11-10-transport/notes/natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- FRR v2, same-window notes/frozen_full_row_revelation_current_identity.md,
  fab9cccc36d5bf514b721e4ced50653d2ffd1ac1.
- BRCI, research/2026-11-10-transport/notes/bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- LFB, research/2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe.
- GAC, research/2026-11-10-transport/notes/integrated_fine_budget_and_general_amplification_criterion.md,
  369338011ea2f0a62edd4920776cbb9245f73264.
- BSC v2, research/2026-11-10-transport/notes/ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e.
