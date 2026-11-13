# Common outer source age realizes the logarithmic scale current

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: COA, version 2 (wording and reference spacing only).
Status: exact actual-family transfer and homogeneous chronology calibration;
independent audit requested. The upper logarithmic boundary remains unpaid.

## 1. One common outer age, with the inner scale still latent

Use the SAME natural law and ordinary mu_c of SAC/NLA, the actual
Gamma_l additive channels, original observed S, immutable I, and all
full physical continuations. Fix the structural A,tau_* of LKB v2 and set

 l_r=A tau_*^(1/sigma)e^(-r/sigma),  r>=0,
 Z=log(tau_*/tau),
 h=h(tau)<=tau.

At each fixed positive Z,h define the ACTUAL population

 nu_bar_(Z,h)(c)=(1/Z)int_0^Z nu_(l_r,h)(c)dr,           (COA1)
 B_bar_Z(c)=(1/Z)int_0^Z K_(l_r)^*mu_c dr.

Each nu_(l_r,h) has its true fixed-l marked-count realization. The
mixture is a positive mixture of those actual path weights, with all
future jumps unchanged. The inner r and every later birth time stay
unobserved. Overlapping markings may be used; no channel rates are
added to the physical generator.

The fixed bounded range l_r<=A tau_*^(1/sigma) is legal after
decreasing the marking prefactor as in the STB audit. Its constants
depend on this fixed structural upper scale.

Since the age is COMMON to all inner scales, the exact equation is

 (partial_c-A_c^*)nu_bar_(Z,h)=(B_bar_Z-nu_bar_(Z,h))/h,
 nu_bar_(Z,h)(0)=mu_0.                                  (COA2)

The exact mild formula is

 nu_bar=e^(-c/h)mu_c
      +int_0^c k_h(a)B_bar_Z(c-a)P_(c-a,c)da.            (COA3)

This differs materially from USL's original family of fixed inner
ages h_r=e^(-r). In particular every source age in COA shrinks with
the OUTER copy scale.

## 2. Constant fine face from the true birth, without a count envelope

STB v2 8a30f8d9d82ae97508e65ba65730ba696582dc91 and its independent
audit 6ca2ffc47079e6c33f76a212b1e40f537319f374 apply directly.

Indeed B_bar_Z is a velocity-only source preserving the ordinary
parent S,x,I and physical birth time. Its receiving beta moment
is uniformly bounded for fixed A. In STB's source bad-level term,
the integrand is independent of inner r, because that indicator
uses theta_alpha at the parent spacetime point before the additive
velocity mark. The r average has mass one. The common k_h(a)
then integrates to at most one after the horizon-to-birth change.

The SAME spacetime classifier works for every inner scale.
Thus, if h(tau_z)<=C exp(-eta z), eta>0, the ACTUAL unrevealed
population has

 int_(z0)^M int_(L0)^(2L0)
       B^I(nu_bar_(Z,h)(L-tau_z)H_(tau_z))dL dz<=C_A,
                    M<=c_f/alpha.                      (COA4)

This is not the false inequality that the Bayes risk of a mixture
is at most the average of its separately refitted Bayes risks.
It is an upper bound by ONE classifier, whose loss is linear in
the actual mixed law.

PCB21/SAC19 likewise apply at each fixed inner r,h. Integrating
them in r with mass one gives the SAME F/U integrated fine-field
correction C_A d_j M. No instantaneous-work improvement is implied.

## 3. The full source, common-age, and upper-scale current

At c=L-tau let v be the posterior of I under nu_bar H_tau and put
R_rec=B(nu_bar H_tau). Write Loss_v for the same current predictor
under every measure in the following display.

At fixed c,Z,

 h partial_h nu_bar
   =(c/h)e^(-c/h)mu_c
       +int_0^c(a/h-1)k_h(a)B_bar_Z(c-a)P_(c-a,c)da.

At fixed c,h,

 partial_Z nu_bar=(nu_(l_Z,h)-nu_bar)/Z.

The exact reverse-age current is therefore

 R_rec'
   =C_Q(nu_bar,v;tau)
       +[R_rec-Loss_v(B_bar_Z)]/h
       +(h'/h)Loss_v(h partial_h nu_bar)
       +[R_rec-Loss_v(nu_(l_Z,h))]/(tau Z).              (COA5)

C_Q is the full actual TBC current under this current population.
The birth receiver, death, seed derivative and common-age derivative
are all present once. There is no inner l derivative in COA5,
because l_r is fixed at each inner r; its moving endpoint is the
last term. The actual selected companion marks remain in Q.

## 4. Uniform observed comparison to the instantaneous LKB population

Let R_ins=B(B_bar_Z(c)H_tau), with its OWN posterior u.
This is exactly LKB's instantaneous log-source observation, whose
noise kernel is H_(tau,A)*k_tau.

RMC6 compares a true additive descendant of any fixed l with its
instantaneous source in colored output variation by C min(1,a/tau).
Its constant is independent of l: the two full focal-leg estimates
are uniform in the starting state, and the Student dilation estimate
for (tau+a)w versus tau w is scale invariant.

Averaging that bound in r before applying COA3 gives

 ||nu_bar H_tau-B_bar_Z H_tau||_(col,1)
                   <=2e^(-c/h)+C h/tau.                 (COA6)

The additive seed is still explicit. Define E=R_rec-R_ins.
Then COA6 bounds |E|, and at the genuine first birth

 E(L)=B(mu_0 H_L)-B(B_bar_Z(0)H_L)<=0.                  (COA7)

The latter is data processing by the independent instantaneous
additive mixture. No partial-seed mixture ordering is asserted.

The scalar identity

                    dR_rec=dR_ins+dE                  (COA8)

accounts for the COMPLETE difference between COA5 and LKB's current.
It does not identify the two posteriors, rows, or physical squares.

## 5. Exact transferred inequality and its correctly normalized potential

Use LKB v2 370bddce4075afc00690479bd4b027b43a1d878c, independently
audited at 3070a4c3f93825de26c2248d0840d8c8b45f549d.
Choose fixed A so that kappa_0=sigma+1-C2 A^(-sigma)>0.
Its SAME-instantaneous-predictor endpoint losses and retained
common defect are denoted L_hi^ins,L_lo^ins,D_ins.

Combining LKB15 with COA8 and R_ins=R_rec-E gives

 dR_rec <=[C1+1/(tau Z)]R_rec d tau
       +[sigma L_hi^ins-kappa_0 L_lo^ins]/(tau Z)d tau
       -c1 D_ins d tau
       +dE-[C1+1/(tau Z)]E d tau.                     (COA9)

Every endpoint loss and D_ins in COA9 belongs to the instantaneous
ordinary-parent law. They are auxiliary signed forms in this valid
scalar transfer; they are NOT newly declared pieces of the
recent population's physical jump square.

The final two terms are a COMPLETE normalized residual.
For W(tau)=e^(-C1 tau)Z(tau),

 W[dE-(C1+1/(tau Z))E d tau]=d(W E).                   (COA10)

Thus this exact transfer has only endpoint potential costs.
It does not make the bare-dE mistake corrected in RMC.

For h(tau)=epsilon tau/(1+Z), the fine physical strip has
|E|<=C epsilon/(1+Z)+C exp[-c(1+Z)/epsilon].
Consequently its weighted fine endpoint costs O(epsilon), and
the coarse endpoint is favorable by COA7.

If a future estimate bounds the remaining instantaneous signed
quantity by A_clock R_ins plus an error, then replacing R_ins by
R_rec also produces the matching -A_clock E. The full integrating
factor still gives only endpoint costs on good clock horizons.
If that future estimate is instead stated under a different prior,
its separate posterior/clock transfer must be proved; COA9 does
not supply it automatically.

The existing native instantaneous work costs C_A d_j/h. For
M=alpha^(-rho), epsilon=M^(-q), q>0, its coefficient-one weighted
bound is C_A alpha M^(3+q), vanishing when rho<1/(3+q).
The immutable fine budget COA4 is independent of epsilon.
This only pays identified bounded-coefficient native work; it
does not pay the upper term sigma L_hi^ins/(tau Z).

## 6. Full homogeneous chronology calibrates the fixed-birth cancellation

A separate exact calibration explains why the fixed-birth
free-focal cancellation alone does not eliminate that top term.

Take an ORIGINAL homogeneous even stable generator q0 nu_Levy,
q0>0, with its full jump activity and a genuine tagged product start.
Reserve the admissible Gamma_l additive channel at small constant
prefactor, leaving every remaining physical mark in the same
homogeneous law. Let P^0_(r,c) be this complete kinetic Levy
continuation and mu_c its ordinary law. This is an admissible
uniformly elliptic original-even model; it is not asserted to be
the selected Student natural law or an alpha-small native profile.

Translation invariance gives exactly

 [K_l^*mu_r]P^0_(r,c)H_tau
       =(mu_c H_tau)*Gamma_((tau+c-r)l).                 (COA11)

The added birth velocity w shifts the later velocity by w and
position by (c-r)w; every later Levy jump remains. Hence the
actual recent output is

 nu_(l,h)(c)H_tau=(mu_c H_tau)*M_(c,tau,h,l),

 M=e^(-c/h)delta_0
       +int_0^c k_h(a)Gamma_((tau+a)l)da.                (COA12)

For a fixed birth r and fixed total horizon L=c+tau,
tau+c-r=L-r is constant. Its fresh-velocity focal coefficient
does indeed cancel along that one birth's physical continuation.

But the recent population also moves its birth edge and age weights.
For fixed l,h, along c=L-tau,

 partial_tau M=(M-Gamma_(tau l))/h.                     (COA13)

To check it without dropping an edge, integration by parts gives

 int_0^c k_h(a)partial_a Gamma_((tau+a)l)da
   =k_h(c)Gamma_(L l)-h^(-1)Gamma_(tau l)
          +h^(-1)int_0^c k_h(a)Gamma_((tau+a)l)da.

The moving upper age edge contributes -k_h(c)Gamma_(L l),
and the seed contributes h^(-1)e^(-c/h)delta_0.
Their combination is exactly COA13.

At a fixed positive tau floor and buffered c, exponential-age
Taylor expansion in L1 gives

 (M-Gamma_(tau l))/h
      ->partial_tau Gamma_(tau l)   as h->0.             (COA14)

The first moment of the exponential age is h; the L1 second
scale derivative bounds the remainder by C h/tau^2, and the
seed layer is exponentially small. Thus the same instantaneous
dilation reappears through the source derivative. Allowing h,l
to move adds their literal parameter derivatives; it does not
alter this accounting.

This is a full homogeneous elliptic chronology calculation,
not a frozen-prior counterexample. It proves only that cancelling
tau+a for a fixed birth does not by itself prove a sign for the
whole recent source. In the heterogeneous natural law the full
kinetic/row commutator must additionally be retained.

## 7. Outcome and remaining action

COA gives a genuine actual recent realization of the LKB
instantaneous scale inequality, using a common outer age and
the newly proved spacetime birth fine classifier. Its exact
normalized potential transfer has no hidden source-age clock.

The explicit remaining gate is still

 sigma L_hi^ins-kappa_0 L_lo^ins-c1 tau Z D_ins,

under the SAME instantaneous mixture predictor, or a genuinely
native alternative keeping the actual age/row commutator.
No upper bound by a tight risk clock plus a vanishing weighted
error has been proved.

Exact dependencies: RMC 762bf747fe17cc3616d92d77489f8cb7b2b9f32b;
STB 8a30f8d9d82ae97508e65ba65730ba696582dc91 and audit
6ca2ffc47079e6c33f76a212b1e40f537319f374; LKB 370bddce4075afc00690479bd4b027b43a1d878c
and audit 3070a4c3f93825de26c2248d0840d8c8b45f549d; SAC 8cb7aba2f85ab5f2476d59afb802e22eeabde1df;
PCB baf9ee27beb960309a751597b31b319747d9d51a; TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.

The original target remains unresolved.

Version record: v1 6f7cc5fa450fcff85003864ac3a44809c5a3e343 is
superseded only for reference spacing and clarification that the
homogeneous original-even calibration keeps all remaining physical
marks; that calibration needs no natural-law companion branch.
