# Marking the partner gives full regular anchored-path factorization

Date: 2026-11-02. Author: /root/signed_current.
Status: conditional consequence of MAC's Borel-right PHASE-Markov
premise; independent audit requested. This identifies more than a
single tag mean, but does not identify the off-graph endpoint law or
the singular-pressure trace.

## MAF1. Keep the original first law and mark the independent partner

Assume the exact additional premise (M) in
`current_markov_anchored_clock_revuz_criterion.md`, frozen
`b815a99722591aa082cc5daff0a51276dc37580a`.
Work on the same buffered regular-pressure set. Let Omega denote the
original full path space, including the source category labels when
they are used. The phase projection has the Borel-right Markov law.

Let Phi be a bounded nonnegative Borel function of the ENTIRE
independent partner path. Define

 A_(Phi,*)((a,b])
   =E'[Phi(omega') sum_(regular meetings r in (a,b])
       |V_r-V'_r| 1_(first endpoint is on the ordinary graph)]. (MAF1)

The mark is integrated out before this is regarded as a first-path
clock. Its interval value depends only on the FIRST path segment on
that interval and the physical time coordinate. The deterministic
partner segment measures are restrictions of the single weighted
full path measure Phi P'. Their restriction consistency is automatic.

One must NOT claim that Phi P' follows the original partner semigroup.
It generally does not, especially for a future-dependent Phi. No such
claim is needed for first-path segment locality, additivity, optionality,
or backward predictability. The first phase law remains the ORIGINAL
Markov law throughout this argument.

Pathwise,

             0<=dA_(Phi,*)<=||Phi||infinity dA_*.   (MAF2)

MAC has identified dA_*=p(t,R_t)dt. The marked clock is therefore
locally finite and continuous. Its characteristic measure is dominated
by ||Phi|| p m. Applying the SAME Revuz uniqueness argument yields a
nonnegative Borel state density p_Phi such that

             dA_(Phi,*)(t)=p_Phi(t,X_t,V_t)dt,
             0<=p_Phi<=||Phi||infinity p            (MAF3)

on the original entrance paths. Domination alone gives a random dt
density; the additive-functional argument is what identifies a
state-measurable density.

## MAF2. Arbitrary first-path multipliers are inserted afterwards

Once MAF3 is a pathwise equality of measures, it can be multiplied by
any bounded Borel first-path functional Psi(t,omega). Adaptedness of
Psi is not needed for THIS multiplication. This is not a stochastic
integral or a future-conditioned compensator calculation.

For bounded Borel base f,

 E integral f(t,X_t,V_t) Psi(t,omega)dA_(Phi,*)(t)
  =integral f(t,z) E[Psi(t,omega)|Y_t=(t,z)]
                                          p_Phi(t,z)m(dt,dz). (MAF4)

Source history tags, their bounded nonlinear functions, and bounded
terminal count functions are particular examples. An unbounded tag
may be included by positive truncation or an explicit integrability
payment; no fixed-h count cap is silently imposed.

## MAF3. Oriented regular pressure is a conditional product

Orient every regular transverse pair so that its unique ordinary-
graph endpoint is first. Let Lambda^or be the resulting measure,
with the same base marginal Pi_ac=p(t,r)dt dr as PPA's symmetric
pressure. It retains both full paths. The factor one half in the
original symmetric definition is exactly cancelled by the two
possible original orientations when forming the anchored-first clock.

Let P_(t,z)^bridge be the regular conditional law of the ORIGINAL
full path given its phase state Y_t=(t,z). This notation denotes a
conditional probability on full paths, not a restarted process.
On the ordinary graph z=(Q(t,r),u(t,r)), write it as P^bridge_(t,r).

MAF4, first for product tests Psi Phi f and then by a monotone class
argument on the standard Borel path spaces, proves the disintegration

 Lambda^or(dt,dr,domega_a,domega_o)
   =Pi_ac(dt,dr) P^bridge_(t,r)(domega_a)
                                  Q^off_(t,r)(domega_o).       (MAF5)

Here Q^off is a probability kernel where p>0; its values where p=0
are irrelevant. The subscripts a and o mean anchored and other.
The OTHER path is sampled from this pressure kernel, not from the
ordinary conditional path law.

Thus the full anchored path bridge is conditionally independent of
the other pressure path given the regular base. This includes all
past source histories and all bounded future marks at the anchored
endpoint. It does not equate the two endpoint distributions.

## MAF4. The regular mixed Monge--Ampere polynomial now factors

Apply this to MDF's bounded count-only Doob martingale

 M_t^g=E[g(B_h(T))|F_t].

Define its two conditional means on regular pressure by

 a_g(t,r)=E[M_t^g|R_t=r],
 b_g(t,r)=integral M_t^g(omega_o) Q^off_(t,r)(domega_o). (MAF6)

MDF's exact pair formula for U_epsilon=U+epsilon U_g, restricted to
this regular physical pressure component, together with MAF5 gives

 MA[U+epsilon U_g]|reg
    =(1+epsilon a_g)(1+epsilon b_g) MA[U]|reg.       (MAF7)

The rank and physical versions are related by the same deterministic
base map as in WCP/PPA. In particular the linear and quadratic
coefficients are

                C_1=(a_g+b_g)Pi_ac,
                C_2=a_g b_g Pi_ac.                 (MAF8)

For distinct bounded labels g,k, polarization gives the mixed second
coefficient a_g b_k+a_k b_g. This is a true conditional regular-part
factorization, derived from an actual Markov additive clock. It is
not a scalar chain rule in the collapsed physical Minty chart.

The count-tilted law itself need not be phase Markov: its rate can
depend on the hidden count label. MDF/WCP justify its pressure formula
in the adapted-row scope, while MAF5 is proved under the ORIGINAL
phase-Markov law. Confusing these two roles would impose an unproved
extra premise or invalidate the argument.

## MAF5. Exact tag mismatch and its actual source payment

For a nonnegative actual tag T, let

 a=E[T|ordinary base],
 b=E_(Q^off) T,
 sigma_T=(1/2)integral(T_a+T_o)dlambda_y.

MAC/MAF give, on the regular chart,

 integral T_a dlambda_y=a sigma,
 sigma_T=(sigma/2)(a+b),
 sigma_T-a sigma=(sigma/2)(b-a),
                  |sigma_T-a sigma|<=sigma_T.      (MAF9)

This pays the geometric correction in TTC without setting it to
zero. For actual exponential-age or logarithmic-age source labels,
SCP's whole-source pressure bound gives respectively

 integral a dPi_ac <=2 Lambda_T(total)<=C h^(eta-1),

 integral_reg |sigma_T-a sigma|dy
                       <=Lambda_T(total)<=C h^(eta-1),          (MAF10)

or the same bounds divided by log(1/h). Both are o(1/h). The fixed
buffered birth/meeting windows and endpoint qualifications in SCP
remain in force. The physical projection correction in TTC has an
additional factor J<=1 and is bounded by the same quantity.

## MAF6. The signed secant still retains an off-endpoint resolvent trace

Let v_o be the other velocity and u the anchored graph velocity.
For a gap cutoff delta>0, MAF5 gives the exact regular tagged flux

 integral_(|v_o-u|>=delta) (T_o-T_a)/(v_o-u) dlambda_y
   =sigma integral_(|v_o-u|>=delta)
           [T_o-a]/(v_o-u) Q^off_y(domega_o).       (MAF11)

The factorization removes hidden anchored-history bias. It does not
bound the right side as delta decreases. Its absolute high-gap bound
is at most 2 sigma_T/delta, but no inverse-gap bound has been asserted.
The other endpoint's recent-count mean is a genuinely different
source/Palm trace, carried by a phase-space clock singular with respect
to ordinary phase occupation.

There is a useful cancellation for a Lipschitz velocity entropy eta:
pointwise on the oriented regular pair,

 [T_o eta(v_o)-T_a eta(u)]/(v_o-u)
       -eta(u)[T_o-T_a]/(v_o-u)
       =T_o [eta(v_o)-eta(u)]/(v_o-u).             (MAF12)

The COMBINED expression is bounded by Lip(eta) T_o and is therefore
paid by 2 Lip(eta) Lambda_T. This is an identity of the combined
pair quantity, not a subtraction of separately integrable fluxes.
It helps identify which velocity-relative component has no inverse
gap; it does not justify differentiating the rough coefficient eta(u)
in a current-divergence equation.

## MAF7. Remaining scope and next action

The regular anchored path distribution, the mixed-pressure factors,
and the averaged-tag geometric correction are now explicit under
the original phase-Markov premise. The off-endpoint law Q^off,
the zero-gap limit of MAF11, the derivative of eta(u) in a putative
normal-current identity, and all ordinary tag traces on Pi_s remain
unpaid. Phase Markovity alone does not make X strong Markov at an
off-graph source state.

The next concrete current calculation is to use the bounded combined
velocity-relative quantity MAF12 while retaining its derivative term,
and determine whether the actual annular source equation supplies a
finite boundary. Independently, the realization premise (M) must be
established for a law adequate for the exact problem before this
conditional factorization can be used there.

## Sources

- MAC and its primary Fitzsimmons--Getoor Proposition 3.8(ii) input.
- MDF, `current_mark_independent_doob_pressure_family.md`,
  `db3b7b12d176d299d3caffee872a90a5d532be63`.
- SCP, `current_source_centered_interpolant_payment.md`,
  `507d70d01b002bb832f9f45a7a96231c0801fc68`.
- PPA, WCP, HLS, TTC, and CMS for their respective scope restrictions.
