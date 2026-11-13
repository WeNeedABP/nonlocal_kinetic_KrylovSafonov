# Fixed-count broad reset bridges preserve the linear native scale

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **FBR**, version 4.
Revision: pre-reward restrictions and classical-cutoff future-J identities
are explicit; the final-old-count variation transfer now uses two fixed
tilts and the SAME baseline harmonic/Bellman fields.
Status: auxiliary actual-law construction and native-interface extension;
independent audit requested. No current gate or communication theorem is
proved. The count and broad receiver scale are FIXED before alpha tends
to zero.

A bounded terminal event can preserve the sharp O(alpha) scale, but its
conditional law must be identified before using a generator. Here the
event is an exact count of an independently marked, constant-rate broad
product channel. Its true conditional generator is a finite-state Poisson
bridge. The original genuine product source is reserved disjointly and
survives unchanged. This gives a particular forced-reset family with
linear calibration; it is distinct from treating an unbounded likelihood
by Holder or silently keeping an old compensator after conditioning.

The older CLR note already proves that stopping a finite-addition
likelihood gives a bounded-density actual law with linear native energy:
research/legacy-root/notes/2026-10-25c/capped_reset_linear_energy_20261025c.md,
904587d099a0406943af82a1ac6e2aa88ba6ee34. Its quantitative agreement with
the uncapped law is credited. Bounded-density transfer itself is not new
here. The contribution is the exact prescribed-count law, its separate
unchanged source, and its compatibility with the current natural Bellman
and recent-population interfaces.

## 1. Reserve two disjoint actual channels

Fix a GSM/NLA classical stage, the original W_j and decoder theta_j,
and the natural full law

  Q_b(t,z,w)=(q_s(t,z,w)+b(t,w))g(v+w)/g(v),
  nu(dw)=|w|^(-d-sigma)dw,
  g=epsilon r,  r(v)=c< v >^(-m),  m=d+sigma,
  eta(v)=r(v)g(v)/a,  a=int rg.

The b controls are the same tag-blind original-even controls as NGB,
with their fixed positive margin. Choose the small structural epsilon
in the genuine original even channel once, before the first-source
construction, so that after reserving that entire even channel and all
allowed b controls a strictly positive original-even lower core remains.
This is permitted by its linear dependence on epsilon; scaling g does
not change g(v+w)/g(v) or the normalized eta. One may run the initial
native cohort with this fixed choice. No previously conditioned source
is silently identified with a different cohort.

In particular the old genuine product half has rate a and receiver eta.
Its old reflected half is retained too. The unused natural core has,
as a density in the RECEIVING velocity v', a uniform lower bound

  Q_res(t,x,v,dv') >= c0 eta(v')dv'.                 (FBR1)

Indeed the original even residual multiplier has a fixed lower bound,
and |v'-v|<=2< v >< v' > implies

  [g(v')/g(v)] |v'-v|^(-m) >= c < v' >^(-2m).

Fix R>=1 and put eta_R(v)=R^(-d)eta(v/R). Then

  eta_R(v)<=R^(d+2sigma)eta(v).

Choose once a_R=c1 R^(-d-2sigma)>0, with c1 small enough that

  a_R eta_R(v')dv' <= (1/2)Q_res(t,x,v,dv')          (FBR2)

for every allowed control. Mark this as an ADDITIONAL broad product
channel, disjoint from the entire old even channel. Every other physical
jump remains in the residual; all full tails and the actual canonical
drift are kept. Standard interlacing realizes its clock as a rate-a_R
Poisson process and its receivers as independent eta_R samples. The
residual path responds to those events and is not independent of them.

The lower-core reservation is an explicit construction premise. It is
not inferred merely from the existence of an old source marker with no
unused lower core. GSM/NLA allow the fixed small-marker choice just
specified, so this premise can be met before running their construction.

## 2. Exact conditioning and unchanged initial cohort

Let c be elapsed time after the observed original first birth S. Fix a
bridge endpoint T_b beyond the entire reward/analysis prefix H_0, with
T_b-H_0>0 structural. Extend the same original bounded even family beyond
the reward strip if necessary; no reward or native estimate is used in
that extra extension. Controls may be disabled after H_0. Let K_c count
the broad channel after S, and fix an integer n>=1. Define

  E_n={K_(T_b)=n},
  p_(n,R)=P(E_n)=exp(-a_R T_b)(a_R T_b)^n/n!>0.       (FBR3)

This probability is the SAME for every original-even control b under
consideration. The broad clock has its constant rate on all of them.
The event is independent of the initial source coordinates S,X_S,V_S,I:
one can either use the explicit independent clock or its conditional
Poisson increments. Thus conditioning on E_n leaves the genuine initial
product cohort, every original birth fiber mass, and both initial color
masses unchanged. In particular K_0=0 is deterministic.

The exact prefix density on the controlled natural marked space is

  h_n(c,K_c)=
    P(Poisson(a_R(T_b-c))=n-K_c)/p_(n,R),             (FBR4)

with value zero when K_c>n. It is the conditional-expectation martingale
P(E_n|F_(S+c))/p_(n,R), bounded by 1/p_(n,R). No equivalence on the whole
original path space is claimed: paths with more than n broad events have
zero conditional mass.

For EVERY nonnegative path functional Z of this same controlled law,

  E_(b,bridge) Z <= p_(n,R)^(-1) E_b Z.              (FBR5)

Unlike a generic exponential-likelihood Holder estimate, this retains
the power one of alpha, with the explicit fixed constant 1/p_(n,R).
The event and the payoff are not assumed independent.

## 3. The true finite-state generator, including its drift

On 0<=c<=H_0, the conditioned broad rate at count k is exactly

  lambda_k(c)=(n-k)/(T_b-c),   0<=k<=n,
  lambda_n=0.                                      (FBR6)

The ratio h_n(c,k+1)/h_n(c,k) is
(n-k)/(a_R(T_b-c)), which proves this by the jump Doob transform.
The receiver stays eta_R. The old rate-a eta source, its reflected half,
and every residual jump leave k unchanged, so their h ratio is one and
their actual compensators are UNCHANGED. In particular the old constant
source remains legitimate under the conditioned law.

For a finite vector of tests F_k(t,x,v), write
Pi_R F_k(t,x)=int eta_R(v')F_k(t,x,v')dv'. The exact generator is

  A_(bridge)^b F_k
   =(partial_t+v.grad_x+L_(Q_b))F_k
     -a_R[Pi_R F_k-F_k]
     +lambda_k(c)[Pi_R F_(k+1)-F_k].                (FBR7)

Here L_(Q_b) is the FULL old natural physical generator applied at fixed
k. The subtraction removes its broad SAME-k product mechanism; the last
term reinstates that mechanism with its true bridge rate and count
increment. F_(n+1) is unused. The residual row is nonnegative by FBR2.
All terms at large marks are literal integrals, not truncation errors.

In a small-mark compensated representation the total velocity drift is

  b_(Q_b)(t,z)
   +[lambda_k(c)-a_R]
       int_(|w|<=1) w eta_R(v+w)dw.                (FBR8)

This correction is absolutely convergent. Dropping it while changing
the finite reset rate would give the wrong law. Equation FBR7 in its
uncompensated finite-channel form already includes it exactly.

The rates on the whole required prefix are bounded by
n/(T_b-H_0). Thus no bridge-end singularity enters the reward or current
calculation. Conditioning itself constructs the actual law; it does not
require an unproved new infinite-activity existence theorem.

## 4. Sharp native reward, harmonic field, and old recent source

Use the SAME original sharp spatial decoder and bounded future reward
Y=int a(t)theta_tilde_j(t,X_t)dt as NLA/NGB. Their original controlled
native estimate, followed by FBR5, gives uniformly over the allowed b

  E_(b,bridge)|Y-I| <= C_(n,R)(alpha+e_j+e_theta).   (FBR9)

Likewise the baseline counted terminal input transfers as

  E_bridge[(1+N_H^old/a)|Y-I|]
      <=C_(n,R)(alpha+e_j+e_theta).                (FBR10)

The old count is the actual preserved rate-a source, with all full
receivers. This assertion comes from its already established original
counted functional; it does not replace the conditioning by an old-law
compensator. More generally every inherited nonnegative native work
functional transfers by FBR5 at its existing scope.

Construct the OWN backward reward field U_(n,R)(t,z,k) on FBR7, rather
than using NLA's old field. At fixed j,n,R this is a finite system of
NLA's backward equations plus bounded finite-rank velocity reset
operators. Those operators map each C_b^ell space boundedly into itself:
x derivatives pass under the receiver integral and incoming-v derivatives
of the integral vanish. Rates are smooth and bounded before H_0. The
same Duhamel construction therefore gives a classical field at the fixed
stage, with constants allowed to depend on j,n,R.

Before reward, U_(n,R)(S+c,Z_(S+c),K_c)=E_bridge[Y|F_(S+c)]. Binary
affinity is still exact. Its full jump square includes broad events

  U_(n,R)(t,x,v',k+1)-U_(n,R)(t,x,v,k)

and all residual same-k marks. The ordinary square identity and FBR9--10
supply the same linear harmonic bracket and counted-bracket estimates as
NLA/HPA, with C_(n,R) in their constants. None is a bracket computed with
the old row after the law change.

Keep k as an observed finite coordinate. At an OLD genuine reset it does
not change, and its true source is exactly

  B_(c,i,k)(dx,dv)=m_(c,i,k)(dx)eta(v)dv.            (FBR11)

The unchanged constant rate a therefore supplies precisely the same
seeded weight L_h=e^(-c/h)+(ah)^(-1)sum_old e^(-age/h). Its equation and
source use the full bridge continuation FBR7. The recent absolute error
is linearly bounded uniformly in h after integrating the age kernel;
pointwise it is bounded by C_(n,R)(alpha+errors)/h. These follow directly
from FBR10 and the NLA/HPT conditioning identities, now for the new own
field. No later reset timestamp is revealed.

The original sharp theta_j ignores k. The integrated classifier proof
therefore retains its logarithmic fine budget with a finite constant
C_(n,R), while the coarse birth has k=0 and the unchanged genuine product
law. One must use the bridge's own posterior. This statement concerns
fixed n,R; it does not assert a fine budget uniform as those parameters
grow.

## 5. The same original-even Bellman control remains available

The b-dependent part of FBR7 is EXACTLY the old transformed operator

  L_b^g F_k=(1/2)int b(w)D_g F_k(w)nu(dw).           (FBR12)

The bridge rate and its normalization do not depend on b. Thus NGB's
finite-annulus Hamiltonian, penalty, verification, and copied-control
construction apply to the finite vector F_k with precisely this D_g,
not an ordinary unweighted centered difference. The baseline is now the
ONE fixed bridge law. Uniform controlled reward fidelity is FBR9.

At fixed control cutoffs, the additional finite-state operators are
bounded on the required classical spaces, so NGB's derivative induction
is unchanged. For cutoff-independent continuity, couple equal count
states with the SAME bridge clock and the SAME eta_R receiver. These
rates are independent of phase; a matched bridge reset makes the two
velocities equal while preserving their position difference. Until an
unmatched old large proposal, count states therefore stay equal. The
old copied-control argument applies, with no new mark derivative or
cutoff-dependent phase modulus assumption.

Consequently the limiting Bellman vector F=F_(n,R), its own harmonic
field U_(n,R), and its own native law have

  E_bridge int int |D_g F_(K_t)|nu dt <= C_(n,R)d_j,
  E_bridge int Gamma_(bridge) F dt <= C_(n,R)d_j,    (FBR13)

where d_j=alpha+e_j+e_theta, and the complete bracket includes count
increments at broad marks. The near-bit bounds are linear in d_j.

The final-count work argument for the OLD entire even channel also
survives. Its fixed small even tilt is among the allowed b controls, and
its channel is disjoint from the broad marker. Under that tilt the broad
count probability in FBR3 is unchanged. Its exact final-count likelihood
on the conditioned law is therefore the usual even-channel likelihood;
there is no extra normalizing ratio. NGB's counted work and, at each classical control cutoff ell, the
exact future-potential identity V_ell-U=E_future int J_ell give

  E_bridge int L_h |F-I|dt <=C_(n,R)d_j             (FBR14)

uniformly in source age. The statement for F is the limit of these
classical inequalities. It is not an assertion that F has an
instantaneous Hamiltonian density J or a new classical equation. The
same order of fixed-alpha classical and control-cutoff limits is retained.
No original sharp modulus is assigned
to F itself, and no full ordinary unweighted A_F is claimed.

## 6. The finite count correction has paid scalar field work

All time integrals and incoming/receiving |F-I| errors in this section
are on the fixed PRE-REWARD strip S+c<=T1, exactly as in NKT. The final
counts and future-J potentials still use their full prescribed horizons.
No |F-I| smallness is asserted after the reward begins, when the natural
comparison is instead with A(t)I.

For completeness, the count extension does not automatically let one
identify the full generator with the paired D_g formula. FBR7 has two
additional finite terms, and these must be paid before using NKT.

First, eta_R<=R^(d+2sigma)eta and the preserved old source imply

  E_bridge int a_R |Pi_R F_(K_t)-F_(K_t)|dt
       <=C_(n,R)d_j.                              (FBR15)

Indeed bound the integrand by the receiver and incoming errors relative
to I. The old eta receiving error is paid by its Campbell identity:
for U it equals the old final-count reward error; for the Bellman gap
use NGB's counted future-J_ell potential at the classical cutoff and
then the receiving-sum passage described below. The incoming error is already linear. This
argument handles the REMOVED same-k reset, which is not a new actual
bridge jump and cannot be paid by pretending it belongs to that count.

For the actual broad term, compensation gives

  E_bridge int lambda_(K_t)
      int eta_R |F_(K_t+1)(v')-F_(K_t)(v)|dv'dt
       <=C_(n,R)d_j.                              (FBR16)

The incoming part uses the bounded rate and ordinary near-bit error.
For the receiving harmonic part, conditioning at each actual broad jump
gives E sum_broad |U_after-I|=E[N_H^broad |Y-I|]
<=n E|Y-I|. For the receiving Bellman gap at each classical cutoff, the sum of its
future-J_ell potentials is at most n times the total J_ell expectation.
All are linearly small by FBR9 and the classical work bounds underlying
FBR13. Then pass to F: local-uniform convergence holds at every actual
receiving state; the old source count is finite with integrable final
count, the broad count is at most n, and the fields lie in [0,1].
Dominated convergence at these finite receiving sums, or Fatou for the
nonnegative receiver integrals, gives FBR15--16 for F. No limiting
instantaneous J density is used. This retains the true k+1 receiver.

Thus the full scalar generator of F is absolutely integrable along the
same law: its old paired part is paid by FBR13, and its finite corrections
by FBR15--16. Doob--Meyer and the symmetric physical jump sums, now
including the marked count change, give NKT's continuous kinetic BV
remainder with expected variation at most C_(n,R)d_j.

The FINAL-OLD-COUNT transfer requires an additional step because the
SAME baseline F-U is not automatically a future-J potential under a
changed law. Choose two fixed numbers 1<gamma<gamma' whose old entire
even-channel tilts remain strictly inside the original control margin.
Write N_H^ev for that actual baseline bridge count. The strict-margin
NGB argument and controlled original-decoder fidelity give, at each
classical cutoff ell,

  E_bridge[(gamma')^(N_H^ev) int J_ell]<=C_(n,R)d_j+o_ell(1),
  E_bridge[(gamma')^(N_H^ev)|Y-I|]<=C_(n,R)d_j.       (FBR17)

The source-normalization probability is unchanged by either tilt. Since
the old entire even-channel intensity is bounded, at every stopping time
R before the fixed horizon,

  E_bridge[gamma^(N_H^ev)|F_R]<=C gamma^(N_R^ev).     (FBR18)

Apply this to the F_R-measurable baseline harmonic error or classical
Bellman gap. Then use their BASELINE conditional representations with
|Y-I| or int_R^H J_ell, respectively. Summing over old source births
introduces at most N_H^ev; summing over broad births introduces at most
n. Both are absorbed by

  (1+N_H^ev)gamma^(N_H^ev)<=C_(gamma,gamma')
                                      (gamma')^(N_H^ev).

Equations FBR17--18 therefore pay the SAME incoming and true receiving
errors used in FBR15--16 after multiplication by gamma^(N_H^ev).
This gives their bounds under the fixed gamma-tilted bridge through its
exact final-count likelihood. No harmonic field is refitted. Pass ell to
the limit as in the previous receiving-sum argument.

For the baseline Doob--Meyer compensator A of F, use NKT's separate
changed-law identity: its drift correction is L_b_gamma^g F, and taking
expectation at the FULL reward horizon, where F(H)=0, gives
E_gamma A_H=E F(S)-E_gamma Y+E_gamma int L_b_gamma^g F<=C_(n,R)d_j.
Localization and uniform integrability are justified as in NKT by the
bounded field and the paid drift; no pre-reward endpoint fidelity under
the new law is presumed. Together with the now paid full baseline
generator under that tilt, this yields

  E_bridge[(1+N_H^ev)TV(B_kin)]<=C_(n,R)d_j.          (FBR19)

Therefore the actual recent weighting of this SAME path remainder costs
at most C_(n,R)d_j/h. This is still a path variation measure, not an
instantaneous product trace or a classical transport derivative of the
limiting field. The two-tilt receiving argument was supplied during the
independent review by /root/smooth_baseline.

## 7. What this enables, and what it does not pay

For each FIXED n,R the construction supplies an actual broad-reset bridge
with a prescribed total count, unchanged initial product coarse face,
unchanged old genuine source, linear sharp-decoder fidelity, full own-law
harmonic/Bellman energy, and the exact D_g and kinetic-variation inputs.
It provides a specific family on which a new communication or signed
current argument may be tested without an alpha-power loss caused solely
by an unbounded likelihood comparison.

It does not prove that many broad resets force the required same-time
spatial overlap in the presence of the untouched rough small jumps. Nor
does it estimate HSF's common mean-velocity flux on this new law. If k is
observed, the ordinary spatial color equations include the finite
k-to-k+1 transition; it may not be erased from a current calculation.
Its reverse Brier contribution has the elementary upper bound by the
maximum finite rate times the current risk: discard the nonpositive
reverse incoming mass and retain its outgoing loss. On the prefix this
is a fixed C_(n,R) clock. The source and all remaining terms still require
their own exact identities.

In particular the constants are not harmless for an alpha-dependent
choice of reset parameters. Formula FBR3 gives

  log(1/p_(n,R))=a_R T_b-n log(a_R T_b)+log(n!).

For large n or R this can dominate a proposed logarithmic fine-budget
length. One may not set n=n(alpha) or R=R(alpha), invoke FBR14 as a
uniform linear budget, and omit this cost. A diagonal would need explicit
new estimates comparing every growing constant with the actual GAC
reciprocal-amplification denominator. No such diagonal is proved here.

## Exact sources

- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
  audit 6b7015a0133bbf424508c04e403df55020babf74.
- NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8,
  audit 8ac242d53d00185ba2b939a3b97983435263110b.
- NKT v1 67572740022fb34a27c07e033f4f4d6797876b72.
- HPA 51a5fcb9f517c62ea3155d1cd1c2315f6646427c,
  audit d7acd1328e5bb31a967205067c6a6ea31daf102e.
- HPT v1 58c0ca3bff86cb10b14414d3a658d63b5d6dd98f,
  audit 63d1303290bdf271dcc5b38d094e0324ce2ae896.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
  BSC 88882729ae4723847f06e644d59d3a4c33dbae9e;
  CLR 904587d099a0406943af82a1ac6e2aa88ba6ee34.
Current-window sources are under research/2026-11-13-continuation/.
The exact original Holder target remains unresolved.
