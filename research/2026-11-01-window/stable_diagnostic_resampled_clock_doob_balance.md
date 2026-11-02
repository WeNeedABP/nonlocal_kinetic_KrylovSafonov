# Independent observation clocks remove the Doob heat-response error

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact terminal-Doob two-clock bookkeeping, conditional on the
audited FWC/PRV/TSO actual-law inputs; independent audit requested.
It supplies no strict coefficient for the large physical entropy.

## RDC1. Two clocks with different roles

Use the same actual original/A path and the fresh selected physical
B channel of RSG. Let C be its ACTUAL time/q clock, retained only as
the future label C_(s,t]. Draw a completely INDEPENDENT Poisson clock
Ctilde with the same deterministic intensity. Only Ctilde builds the
Gaussian observation, with covariance

    Sigma_tilde=tau sum_(u in Ctilde_(s,t])
                       q L_(u-s) L_(u-s)^T,
    L_a=(-a theta,theta).

Retain Ctilde_(s,t] as an auxiliary observation label. Its Gaussian
marks, a fixed rational/Student velocity noise of scale R, and any
positive spatial base are independent observation noises. The actual
physical path is never driven by Ctilde. Neither the physical control
nor the A source reads the fresh B/REST tags or the auxiliary clock.

For an exact matching formula below, the selected physical B row
must have the SAME Gaussian-mixture current law as the auxiliary
row at L_0. If the physical endpoint law is truncated or has another
temperature, retain its actual distinct J_v and the unmatched terms;
the displayed cancellation is not asserted for that mismatch.

The actual terminal weights conditioned on complete current history
and C are TSO's

    alpha_s^t=2-exp(-lambda_A(t-s)/2)W_s,
    beta_s^t=exp(-(t-s)/h)Z_h(s)+R_s^{t,C},
    0<=R_s^{t,C}<=K_ell=C min(ell/h,1), ell=t-s.

The old multiplier is independent of future C. Conditional on C,
both physical prior measures are independent of Ctilde. The final
entropy F(s,t) is averaged over BOTH future labels after forming
the common-observation perspective on each fiber. Past B labels
are averaged before entropy, as in FWC.

## RDC2. Current-time turnover of the two labels

First restrict both clocks to finite annuli. Their configurations
have a product Poisson reference law, and their event times do not
coincide almost surely. The two Janossy differentiations of FWC can
therefore be made separately.

At a current ACTUAL B point, the independent auxiliary observation
does not gain or lose a Gaussian atom. If M0 is the no-extra-actual-
point pair, its incoming Palm prior is

    Ubar_q=M0+(0,e_q).

The exact deletion/survival contribution is consequently

    DH(M0)[M_q^post-Ubar_q]-B_H(Ubar_q||M0).        (RDC1)

There is NO incoming common Gaussian heat loss at this actual-clock
deletion. The first term is the real postweighted state operator.
PRV/TSO8 reclassification decomposes its q integral into

    C_B=-J_v(M0)+C_B,corr,                         (RDC2)

where J_v is the full common entropy dissipation of the matching
constant physical B row. The optional remainder C_B,corr is paid by
the actual REST/source-rate Hilbert energy; the other actual state
terms have the same TSO payment. The bare Palm Bregman in RDC1 is
the existing PRV term, not a new artificial-clock Bregman.

At a current AUXILIARY point there is no physical state jump and
no change of either actual terminal prior. Before the label leaves,
the observation is G_(q,0)M0; afterward it is M0. Its deletion and
survival terms reduce exactly to

    L_v(M0)=H(M0)-H(G_(q,0)M0).                    (RDC3)

No reclassification or lower physical row is used for RDC3: Ctilde
is an independent observation device. All state operators in RDC1--2
continue to use the actual endpoint law.

## RDC3. Terminal turnover and exact independent-prior GHC

Adding an ACTUAL B point at the terminal t changes neither terminal
flag nor terminal recent payoff: B is not an A birth. Its terminal
label boundary therefore contributes zero. The remaining terminal
weight derivative is the actual incoming T_weight from TSO.
Adding an AUXILIARY point at t adds Gaussian heat in direction L_ell
and contributes -L_tilt. Thus the two weak equations have the form

    partial_s F=P_St+C_other-J_v+C_B,corr
                         -B_Palm+L_v,
    partial_t F=T_weight-L_tilt.                  (RDC4)

Here P_St is the residual Student/rational current after the usual
continuous auxiliary covariance transport correction; C_other
contains the real REST and A state terms in the TSO convention.

Most importantly, conditional on C the actual Doob prior is fixed
and independent of Ctilde. GHC can therefore be applied EXACTLY to
that prior, then averaged over C:

    E(P_St-P_phys)=L_tilt-L_v.                     (RDC5)

Unlike the same-clock construction, this identity needs no bounded-
future-prior heat-response comparison. The current, terminal weights,
sources and Palm terms are still those of the original actual law.

For the matching common Gaussian row write J_v=L_v+B_v, where B_v is
the common-heat Bregman of HFC2. Summing RDC4 along a fixed lag gives

 d_s F=P_St+C_other+T_weight+C_B,corr
                            -B_v-B_Palm-L_tilt.  (RDC6)

Rewriting P_St by the exact RDC5 yields instead

 d_s F=P_phys+C_other+T_weight+C_B,corr
                                   -J_v-B_Palm.  (RDC7)

The surviving B_v in RDC6 is thus part of the genuine selected
physical vertical dissipation, not a second independent gain. Its
ODG lower bound can only strengthen that displayed vertical quantity;
it does not create a spatial or terminal-tilted dissipation in RDC7.

## RDC4. Scope of the paid critical identity

At fixed R, the common vertical loss and dissipation obey

    0<=J_v<=C_R N int q nu_B(dq),

by the rational relative velocity derivatives. PRV pays B_Palm;
TSO pays C_other and C_B,corr; and
T_weight=-F/h+E_weight with the existing mass budget. Therefore
RDC7 gives the same coefficient-one physical identity

    P_phys=d_s F+F/h+E,  ||E||_TV<=C_T,R/h.         (RDC8)

There is no Gaussian prior-response debt here. Finite-to-infinite
passage can use the existing positive-background current convergence;
at each fixed positive spatial Student background all needed kernel
scores are bounded. Actual and independent clock bands are exhausted
separately, or through one common countable exhaustion, and good lag
slices are selected after fixing the observation parameters. No
unproved zero-spatial-blur current convergence is part of RDC8.

## RDC5. What fresh-clock contraction actually controls

At a fixed pair (s,t), augment the initial history by the independent
auxiliary clock and observation randomness. The current observation
Y is then measurable from this augmented past, and actual future C
is still Poisson and independent of it. FCE's conditional contraction
is now legitimate for a B/REST-invariant future payoff, including the
bounded compensator running payoff defining R_s^{t,C}. This removes
the same-clock side-information obstruction identified in FCE6.

It does not contract the complete spatial entropy. Let rho be the
unweighted law of Y, including any retained independent auxiliary
clock label, and write m(Y)=rho(Y) E[alpha_s^t|Y]. After coarsening
the current history to Y, this old observed measure is independent
of C and the ratio has the form

    r_C(Y)=a(Y)+b_C(Y),
    a(Y)=E[exp(-ell/h)Z_h(s)|Y]/E[alpha_s^t|Y],
    0<=b_C(Y)<=K_ell.

The whole possibly large past-cohort ratio a is C-independent.
Since psi''(u)=1/(1+u), the exact actual-clock label gap satisfies

 0<= E_C H(m,n_C)-H(m,E_C n_C)
    <=(1/2)int m Var_C(b_C|Y)/(1+a(Y))
    <=(M/2)K_ell^2.                               (RDC9)

FCE can improve the variance of this bounded FUTURE part by its
strict factor, using the compensator payoff rather than a raw future
birth sum. It leaves the C-independent entropy of a untouched. In
particular when the future-birth remainder R_s^{t,C} is zero, actual
clock label information is zero
although that past spatial entropy can be arbitrary. Consequently
the newly valid FCE conditioning does not by itself replace the
coefficient one in RDC8 by a strict coefficient.

The remaining concrete obligation is an actual signed Student/
rational-current estimate in RDC6, or a chronological comparison
that relates its terminal-tilted dissipation and FCE future gap to
the large past entropy. The present calculation establishes neither
and does not identify the two independent clocks.

## RDC6. Moving the FCE interval back reintroduces an endpoint problem

The large ratio a(Y) records births BEFORE the current time s.
To make that payoff genuinely future-random for FCE, one would have
to start its interval at an earlier time u<s. The same observed
physical endpoint Z_s then depends on the actual clock on (u,s].
Resampling the auxiliary covariance alone does not remove this
physical endpoint dependence. Thus Y is no longer an incoming
H_u-measurable observation for that earlier FCE application, and
the endpoint-conditioning obstruction of FCE6--7 applies again.

A valid earlier-anchor argument must pay the information difference
between the real current endpoint and an incoming, clock-independent
observation on the SAME source law. It cannot be obtained by relabeling
Ctilde as the actual clock, nor by applying the future response bound
RDC9 to the already accumulated cohort. This is a concrete remaining
interface rather than a failure of FCE's valid conditional theorem.
