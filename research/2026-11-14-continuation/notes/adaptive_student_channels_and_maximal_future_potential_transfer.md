# Adaptive Student channels and same-law future-potential transfer

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **NCT**, version 1.
Status: proved positive conditional extension, independent audit requested.
NCG v1 remains unchanged. The object transferred below is a RAW FUTURE
POTENTIAL, not instantaneous receiving curvature or a new kinetic law.

## 1. The fixed two-sided gap

Use NCG's same-reward envelopes F^+, F^-, their gap

    Psi=F^+-F^-,        0<=Psi<=1,
    K=A_gF^++A_gF^-.

The original natural baseline is Q=q_s g(v+w)/g(v), with the original
Student ground g. NCG4 proves, from every (t,z), under any original-even
finite-rate perturbation b satisfying |b|<=r/2,

    E^b_(t,z) int_t^H K(s,Z_s)ds<=C Psi(t,z).       (NCT1)

The same finite-annulus argument shows that Psi is a nonnegative
supermartingale under each such law. Also A_gPsi<=K pointwise by the
triangle inequality. The controlled law in NCT1 retains the full
physical row and every receiving mark.

## 2. A future-potential domination transfers through a finite channel

Let B>=0 be a Borel state/time work density on the SAME baseline, and
suppose its baseline potential satisfies the POINTWISE hypothesis

    W_B(t,z):=E_Q,(t,z)int_t^H B(s,Z_s)ds
                             <=C_B Psi(t,z).          (NCT2)

This is a real hypothesis; an aggregate estimate E int B<=C d_j alone
does not imply it. In particular W_B is bounded and nonnegative.

Let a_l be a genuine original-even subchannel, 0<=a_l<=q_s, with full
natural rate ell_l^g<=C_ch kappa_l. Put kbar_l=1+kappa_l and

    u_l=c/kbar_l,       b_l=u_l a_l,

where c>0 is the same small structural number as in NCG, so
|b_l|<=r/2. Denote the natural channel generator by L_(a_l)^g.

For B_m=min(B,m), its baseline potential W_m obeys the exact finite
perturbation identity

    E^(b_l)_(t,z) int_t^H B_m(s,Z_s)ds
       =W_m(t,z)+E^(b_l)_(t,z)int_t^H
                                   L_(b_l)^g W_m(s,Z_s)ds.   (NCT3)

One does not differentiate W_m to use this identity. On each interval
between the additional finite-rate b_l events, the baseline potential
martingale is W_m plus its accumulated B_m. Interlace these baseline
pieces and compensate the additional finite event increments. The
bounded potential and bounded perturbation rate justify this argument;
its terminal value is zero. Equivalently NCT3 is the bounded finite-rate
Duhamel identity for a potential. No regularity of the baseline density
is needed.

Since the added channel is nonnegative, discard its subtractive sender
term and use W_m<=C_BPsi:

    L_(b_l)^g W_m
       <=C_B u_l int a_l(w)g(v+w)/g(v)Psi(v+w)nu(dw).

Evenness BEFORE the ground transform gives the exact receiving identity

    int a_l g'/g Psi'
       =ell_l^g Psi+(1/2)int a_l D_gPsi nu
       <=C_ch kappa_l Psi+(sup q_s/2)K.             (NCT4)

Under the actual b_l law, the supermartingale bound on Psi and NCT1
therefore pay NCT3. Since u_l kappa_l<=c and u_l<=c,

    E^(b_l)_(t,z)int_t^H B_m ds<=C C_BPsi(t,z).

Monotone convergence in m proves the same for B. Applying NCG's exact
marked likelihood then yields, for the retained count N_l,

    E_Q,(t,z)[exp(theta Delta N_l/kbar_l)
                           int_t^H B(s,Z_s)ds]
                          <=C C_BPsi(t,z).             (NCT5)

Thus a nonnegative work density whose BASELINE future potential is
dominated by Psi inherits normalized final-count work. It need not
already have a separately proved controlled-law budget. The proof used
the actual receiving Psi in NCT4, not an unproved curvature bound for
W_B. The dependence on C_B is linear.

## 3. Predictable scale schedules and a weighted event clock

The same mechanism permits a predictable choice of a channel at each
physical time. Write a_s=a_(l_s), kappa_s=kappa_(l_s), and assume the
same uniform coefficient and rate bounds as above. Let M be the actual
counting measure of the ENTIRE selected even channel, including every
companion branch. Its normalized event action after t is

    C_(t,u)=sum_(t<R_k<=u) 1/(1+kappa_(R_k)).          (NCT6)

The scale is selected from the premark history. It may vary in time and
with the current physical state. Only ONE subchannel is designated at
each time; no sum of all scale reservations is made.

First restrict the designation to times kappa_s<=R. This gives a finite
bounded rate. Tilt this whole selected channel by

    gamma_s=1+c/(1+kappa_s).

The likelihood's compensator is bounded by c C_ch H, uniformly in R
and in the schedule. Its logarithmic jump factor is at least
(c/2)C_(t,H)^R. The added natural perturbation rate is at most c C_ch,
and its original-even coefficient remains inside r/2.

NCT3--4 work without change for this predictable perturbation: multiply
the receiving expression in NCT4 by u_s=c/(1+kappa_s), which bounds
it by C(Psi+K). Apply NCT1 and supermartingality under the actual
perturbed law. Consequently, both for K and for every B satisfying
NCT2,

    E_Q,(t,z)[exp(theta C_(t,H)^R) int_t^H B(s,Z_s)ds]
                              <=C C_BPsi(t,z),         (NCT7)

with constants independent of R. For B=K use NCT1 with C_B absorbed.

The full normalized action exists even if the unweighted selected
count has infinite activity near an endpoint. Its compensator obeys

    E_Q,(t,z) C_(t,H)
       =E int_t^H ell_(l_s)^g/(1+kappa_s)ds<=C_ch H.

Hence C_(t,H)<infinity almost surely. The truncated actions increase
to it as R increases. Monotone convergence in NCT7 proves

    E_Q,(t,z)[exp(theta C_(t,H)) int_t^H B(s,Z_s)ds]
                              <=C C_BPsi(t,z).         (NCT8)

No limiting tilted law is asserted or needed in this last passage;
the conclusion concerns the ONE unchanged original marked process.
Conditional versions after original stopping times follow by restarting
the proof with the actual present state and future count action.

For example l_s^sigma proportional to T-s gives kappa_s proportional
to (T-s)^(-1). Every finite fine floor is covered, and NCT8 remains
uniform as that floor decreases. This is a count/work statement only;
it does not by itself define a new infinite-activity birth experiment.

## 4. Full-tail ground-weighted Student receivers are actual channels

Let r_l be VSC's complete Student probability kernel and put

    kappa_l=c_0 l^(-sigma),      0<l<=1,
    a_l(w)nu(dw)=kappa_l r_l(w)dw.                 (NCT9)

Indeed

    a_l(w)=c_0 c_(d,sigma)
             (|w|^2/(l^2+|w|^2))^((d+sigma)/2)

is even and uniformly bounded. Choose c_0 structurally small enough
to reserve this channel within a fixed fraction of the original lower
row. No companion branch is needed because the original density itself
is even. Its natural total rate and normalized receiving kernel are
EXACTLY

    ell_l^g(v)=kappa_l g_l(v)/g(v),
    g_l=P_lg,
    K_l^g h(v)=P_l(gh)(v)/g_l(v).                   (NCT10)

VSC gives structural upper and lower bounds on g_l/g for 0<l<=1.
Thus ell_l^g is comparable to kappa_l. Its rate is generally state
dependent; it is not renamed a constant-rate additive source. Every
Student tail remains in the channel and in its receiver.

Apply the adaptive estimate to these channels. Conditional expectation
after an actual event, followed by Tonelli, gives the exact future-work
identity

    E_(t,z) sum_(t<R_k<=H)
          W_B(R_k,Z_(R_k))/(1+kappa_(R_k))
       =E_(t,z)int_t^H C_(t,s) B(s,Z_s)ds.         (NCT11)

The postjump state is essential. The potential in NCT11 is always the
baseline future potential of the same field/work; channel designations
do not change the physical baseline law. Since C_(t,s)<=C_(t,H), NCT8
pays the right side by C C_BPsi(t,z).

Marked compensation and NCT10 rewrite the left side as

    E_(t,z)int_t^H [kappa_(l_s)/(1+kappa_(l_s))]
          [g_(l_s)(V_s)/g(V_s)]
          K_(l_s)^g W_B(s,Z_s)ds.                  (NCT12)

Both displayed prefactors have structural positive lower bounds when
0<l_s<=1: kappa_l>=c_0 and g_l/g>=c. Therefore

    E_(t,z)int_t^H K_(l_s)^g W_B(s,Z_s)ds
                              <=C C_BPsi(t,z)         (NCT13)

uniformly over EVERY predictable scale schedule, including schedules
with no positive lower scale. This is the requested full-tail Student
receiving version of NCG's raw future-work transfer.

## 5. Strong native maximal control and its simpler direct proof

The adaptive formulation permits a pointwise near-maximizing scale.
Because W_B is bounded, l->K_l^gW_B(t,z) is continuous for positive l;
positive rational l in (0,1] suffice for its supremum. Its measurability
follows from the countable family of Borel convolutions.

For epsilon>0 select the first rational scale in a fixed enumeration
whose value is within epsilon of this supremum. Evaluating that Borel
rule at (s,X_(s-),V_(s-)) makes it predictable. Apply NCT13, then let
epsilon decrease to zero. This proves the STRONG maximal potential
estimate

    E_Q,(t,z)int_t^H sup_(0<l<=1)
                  [P_l(g W_B)(s,X_s,V_s)/P_lg(V_s)]ds
                              <=C C_BPsi(t,z).         (NCT14)

No logarithmic factor or smallest-scale cutoff occurs. The supremum
is INSIDE the ordinary original occupation integral. The adaptive
argument above is valid, but this particular maximal bound also has
a SHORTER proof and a wider scope, which should be used when no
actual event or normalized count is needed.

Indeed VSC's centered convolution identity applied to Psi gives

    |K_l^gPsi-Psi|<=C l^sigma A_gPsi<=C l^sigma K.

For any nonnegative Borel field H_0<=C_BPsi, positivity therefore gives

    sup_(0<l<=1)K_l^gH_0<=C_B[Psi+C K].           (NCT15)

Supermartingality of Psi and NCT1 at b=0 pay the conditional time
integral of the right side by C C_BPsi(t,z). Taking H_0=W_B proves
NCT14 directly. This does not require H_0 to be a future potential.
It is the fixed gap's pointwise curvature and positive-kernel
comparison, not a general L1 maximal theorem.

Thus the genuine role of NCT2 is in the conditional controlled-law
and normalized-count work estimates NCT3--8, and in the exact future
receiving identity NCT11. The maximal assertion NCT14 should not be
presented as requiring that longer argument.

Taking B=K is unconditional in this setup. More generally NCT14 applies
to any newly established work density with potential bounded by C_BPsi.
If that potential has an additional small factor, for example
W_B<=C_B delta Psi, the same factor delta remains on the right side.

For SVS's exact stable regularizations with ages 0<a<=1, the complete
kernel comparison p_a<=C r_(a^(1/sigma)) and comparable grounds give
the same estimate with the supremum over stable ages. This changes
only the observation of the potential, not the actual channel used in
the proof.

## 6. Source use and the precise remaining gap

The original source satisfies E Psi(S,Z_S)<=C d_j. Hence all estimates
above have linear native cost after that unchanged source average.
They provide actual receiving and adaptive-scale access to raw future
work, with no source-age inverse and no assumed occupation density.

They do NOT replace W_B by B. In particular there is no assertion of
E int sup_l K_l^g A_gF<=C d_j merely from NCT14 with B=A_gF: the
displayed receiving object would be its FUTURE potential. A new spatial
or kinetic reference continuation remains a different law, and no
control radius is renewed by these estimates. The native communication
and exact target remain unresolved.

## Exact dependencies

- NCG v1, `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`, frozen and root
  reconstructed: two-sided conditional gap, interior shift and likelihood.
- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`: Student kernel
  and complete ground comparisons.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, only for the
  exact stable observation corollary.
- PCB v1, `baf9ee27beb960309a751597b31b319747d9d51a`: inherited aggregate
  count/work interface, distinguished explicitly in NCG.

The Student and predictable-scale extensions were requested by /root.
The positive-potential finite perturbation is an additional consequence
proved here. The maximal conclusion is also recorded with its simpler
direct VSC/gap proof NCT15, found during self-audit, so its proof cost
and actual hypothesis are not overstated.
