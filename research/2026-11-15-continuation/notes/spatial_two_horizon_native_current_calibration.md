# Several outgoing horizons do not remove the native coefficient current

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **THC**, version 1.
Status: explicit genuine-law auxiliary calibration; independent audit
requested. No statement about the full sharp-failure package or the
classical Holder target is proved or refuted.

The characteristic variables S^T=X+(T-t)V are useful actual-path
projections. Their separate scalar jump rows are even and elliptic, but
their colored conditional rows need not agree. This note proves that
using two, or any fixed finite number, of horizons does not by itself
repair the current sign: one smooth common original row and one full
product-velocity source make ALL their Brier risks initially DECREASE.
The example retains the entire physical jump process and uses no Markov
projection or independence of a residual future from its initial state.

There is an exact complementary limitation. Observing two distinct
outgoing coordinates JOINTLY recovers the entire phase. That removes
hidden physical-coefficient covariance but also removes the literal
spatial-color source loss. A full-block two-horizon bracket is positive
definite, yet the earlier focal law shows that this alone cannot imply
a terminal density. Genuine time-integrated same-field work is still
needed beyond these projection identities.

## 1. Actual characteristic identities and the intended test

For an actual original kinetic law with X'=V and increment-even jump
density q(t,X,V,w)|w|^(-1-sigma), fix T_i and set

    h_i(t)=T_i-t,       S_i(t)=X_t+h_i(t)V_t.

Pathwise product differentiation gives

    dS_i=h_i(t)dV_t.                                    (THC1)

For bounded C^1-time/C^2-space tests phi and a true stopping time tau
before the horizons, the actual martingale identity is

    E[I phi(tau,S_i(tau))]-E[I phi(s,S_i(s))]
      = E integral_s^tau I {partial_t phi(t,S_i)
             +integral [phi(t,S_i+h_i w)-phi(t,S_i)
                  -1_(|w|<=1)h_i w partial_z phi(t,S_i)]
                         q(t,X,V,w)|w|^(-1-sigma)dw}dt.
                                                               (THC2)

I here is an immutable bounded label measurable at the actual birth.
All true receiving and exit values are retained. The odd truncation
term vanishes under symmetric integration; keeping it makes integrability
explicit. There is no first velocity moment in this bounded-test formula,
because the ballistic transport has already canceled exactly.

After disintegration, each colored scalar projection has a rate between
lambda h_i^sigma and Lambda h_i^sigma in its own jump coordinate. Its
coefficient is the ACTUAL conditional average of q given that projection
and color. These two colored averages need not coincide merely because
the phase row q is common. No new projected process is selected here.

For a smooth positive output density at a fixed time, let

    u_i(z)=E[I | S_i=z],
    R_i=E[I-u_i(S_i)]^2,
    delta_(i,w)u_i=u_i(S_i+h_i w)-u_i(S_i),
    Delta2_(i,w)u_i=u_i(S_i+h_i w)+u_i(S_i-h_i w)-2u_i(S_i).

At times where the Bayes-density derivative is legitimate, the exact
forward physical current is

    R_i'=D_i-C_i,
    D_i=E integral q |delta_(i,w)u_i|^2 |w|^(-1-sigma)dw,
    C_i=E integral q (I-u_i(S_i))Delta2_(i,w)u_i
                                            |w|^(-1-sigma)dw.
                                                               (THC3)

The posterior-response derivative cancels by the Bayes normal equation.
Evenness combines the two linear receiving increments into Delta2.
Equivalently C_i is the exact colored conditional coefficient covariance
tested against the SAME posterior second difference. D_i is nonnegative;
C_i has no general favorable sign. We prove legality directly at the
specific source below, rather than assume a rough general posterior trace.

## 2. A complete finite-horizon counter-current theorem

Fix 0<sigma<2, 0<lambda<Lambda, and ANY finite list of positive numbers

    h_1,...,h_n>0.

There exist delta>0 and one globally smooth-in-phase, time-independent
original-even row q_delta(x,v,w), with

    lambda<=q_delta<=Lambda,

which equals a constant outside one fixed finite small-mark annulus,
and a conservative actual kinetic law with source

    P(I=0)=P(I=1)=1/2,
    X_0=(2I-1)delta,
    V_0 independent of I with density
       r(v)=c_sigma(1+v^2)^(-(1+sigma)/2),                (THC4)

such that for T_i=h_i and S_i(t)=X_t+(h_i-t)V_t, every actual risk is
right differentiable at t=0 and

    R_i'(0)<0,             i=1,...,n.                    (THC5)

Thus even averaging a finite family of positive-horizon projected Brier
currents does not have an automatic nonnegative sign under a common
original row. The source is a genuine full product velocity source,
and I is exactly readable from its initial spatial coordinate.

The theorem is only an initial-current calibration. It does not assert
one common near-bit spatial field throughout a fixed old-source interval,
nor the native derivative/work budgets required by the research problem.

## 3. Exact source posteriors and their small-separation expansion

Write ell(v)=log r(v). All derivatives of ell of positive order are
bounded. At the source, the colored density of S_i is

    p_(i,1)(z)=(1/(2h_i))r((z-delta)/h_i),
    p_(i,0)(z)=(1/(2h_i))r((z+delta)/h_i),
    u_(i,delta)=p_(i,1)/(p_(i,0)+p_(i,1)).                (THC6)

These densities are smooth and strictly positive. The log likelihood
ratio is

    ell(z/h_i-delta/h_i)-ell(z/h_i+delta/h_i).

Taylor expansion, followed by the smooth logistic function, gives
uniformly in z, for each fixed h_i,

    u_(i,delta)(z)=1/2+delta U_i(z)+O(delta^3),
    U_i(z)=-(1/(2h_i))ell'(z/h_i).                       (THC7)

Bounded ell''' gives the uniform Taylor remainder, and bounded ell'
keeps the log likelihood in a uniformly small interval. Differentiating
the log likelihood once also gives

    ||u_(i,delta)-1/2||_infinity
        +||partial_z u_(i,delta)||_infinity <=C_i delta.

In particular the complete receiving increment satisfies

    |u_(i,delta)(z+h_i w)-u_(i,delta)(z)|
                            <=C_i delta min(|w|,1).      (THC8)

No physical mark cutoff is used in THC8. Its square is integrable
against the full stable measure for every 0<sigma<2.

## 4. One smooth original row aligns all the covariance currents

Choose a smooth function theta_delta:R->[0,1] equal to zero in a
neighborhood of -delta and one in a neighborhood of +delta. Thus
theta_delta(X_0)=I exactly. Let chi be any nonzero nonnegative even
smooth function, bounded by one, supported in a fixed annulus

    0<r_1<|w|<r_2<1.

For an arbitrary phase (x,v), define the even mark function

    B_delta(x,v,w)=sum_(i=1)^n
       [theta_delta(x)-u_(i,delta)(x+h_i v)]
       {u_(i,delta)(x+h_i v+h_i w)
          +u_(i,delta)(x+h_i v-h_i w)
          -2u_(i,delta)(x+h_i v)}.                       (THC9)

Set

    q_0=(lambda+Lambda)/2,
    epsilon=(Lambda-lambda)/4,
    q_delta(x,v,w)=q_0
           +epsilon chi(w)tanh(B_delta(x,v,w)/delta).   (THC10)

This is ONE deterministic common phase row, not a row reading a hidden
label. It is smooth in phase, even in the ORIGINAL w, and lies strictly
inside the required ellipticity interval. Its phase derivatives are
bounded at every fixed delta; they are not asserted uniform as delta
decreases. Outside the declared finite annulus it is exactly q_0.

At the actual source put

    B_(i,delta)(I,V,w)
       =[I-u_(i,delta)((2I-1)delta+h_i V)]
           Delta2_(h_i w)u_(i,delta)((2I-1)delta+h_i V),
    B_delta=sum_i B_(i,delta).

For every fixed w, E B_(i,delta)=0 by the source posterior identity.
Consequently the constant q_0 part of every C_i in THC3 vanishes,
and the exact remaining current is

    C_(i,delta)=epsilon E integral chi(w)
          B_(i,delta)tanh(B_delta/delta)|w|^(-1-sigma)dw.
                                                               (THC11)

THC7 and the bounded source shifts give pointwise, with uniform bounded
majorants on the finite annulus,

    B_(i,delta)/delta -> B_(i,0)
        =-(I-1/2)/(2h_i)
                 [ell'(V+w)+ell'(V-w)-2ell'(V)].       (THC12)

Let S_h=sum_i h_i^(-1)>0 and B_0=sum_i B_(i,0). Then

    B_(i,0)=[h_i^(-1)/S_h] B_0.

Every horizon has the SAME limiting sign. Furthermore

    L=E integral chi(w) B_0 tanh(B_0)|w|^(-1-sigma)dw>0. (THC13)

To see strictness, ell'(v)=-(1+sigma)v/(1+v^2) is nonzero, bounded,
and tends to zero at both infinities. For any w!=0 its centered second
difference cannot vanish identically: that would make its values along
every w-lattice affine, hence constant by boundedness, and then zero
by the limit at infinity. Continuity and positivity of r therefore give
a positive set on which B_0!=0 wherever chi is positive. There
B_0 tanh(B_0)>0. The annular integral is finite.

Dominated convergence in THC11 now proves, for EVERY i,

    C_(i,delta)/delta
           -> epsilon [h_i^(-1)/S_h] L>0.               (THC14)

On the other hand, THC8 and the full stable upper bound give

    0<=D_(i,delta)<=C_i delta^2
       integral min(|w|^2,1)|w|^(-1-sigma)dw
                    <=C_i' delta^2.                    (THC15)

Choose one sufficiently small positive delta for the finite list.
Then D_(i,delta)-C_(i,delta)<0 for all i, proving THC5 once the
actual-law differentiability below is supplied. This is stronger than
merely showing nonzero colored row covariance at a frozen prior.

## 5. Actual process and legality of the initial Brier derivative

There is an elementary full-law construction. Use the translation-
invariant even baseline

    q_base(w)=q_0-epsilon chi(w)>0.

Its full stable-comparable Levy process drives V between potential
proposal times. The remaining nonnegative row is

    q_delta-q_base=epsilon chi(w)[1+tanh(B_delta/delta)],

dominated by the finite measure 2epsilon chi(w)|w|^(-1-sigma)dw.
Take an independent Poisson proposal process with that measure and
accept a mark w with probability [1+tanh(B_delta(X,V,w)/delta)]/2
at its actual sender. At an accepted mark add w to V; at a rejected
proposal retain the phase. Between proposals integrate the actual
velocity to obtain X. There are finitely many proposals on every
bounded time interval, so interlacing constructs a conservative strong
law directly. The complete baseline small and large stable marks
remain. The actual accepted intensity is precisely q_delta nu; all
its symmetric-truncation drift terms are zero by evenness.

For clarity, the initial Bayes derivative can be justified in L^1
without a general theorem about a projected process. In the absence
of proposals, the actual outgoing coordinate is

    S_i(t)=X_0+h_i V_0
                +integral_0^t (h_i-u)dL_u^base.

This is an independent convolution of each smooth source density in
THC6. Its L^1 right derivative is the baseline generator with mark
h_i w, applied to that density. The density has integrable first two
derivatives, and the full generator is L^1-bounded by the standard
paired-small/finite-large calculation.

One proposal contributes its actual accepted receiving shift
(h_i-u)w. Conditional on the baseline path before that proposal,
its acceptance probability is the smooth bounded function of
X_0+uV_0+X_u^base and V_0+V_u^base specified above. As t decreases
to zero, this converges to the source acceptance probability.
The initial-velocity-to-source-output map is affine with nonzero
slope h_i, so bounded convergence in the initial r(v)dv integral,
L^1 continuity of translations, and the finite proposal-mark measure
give the corresponding source gain-minus-loss derivative in L^1.
Two or more proposals have probability O(t^2), so their total variation
contribution is o(t). The proposal construction retains the dependence
of its later acceptances on the full actual state; only the rigorous
first-order expansion uses the single-proposal contribution.

Thus each colored output density is L^1 right differentiable at zero,
with exactly its original-row adjoint action. The Brier integrand
xy/(x+y) is Lipschitz on the nonnegative quadrant and differentiable
where x+y>0; its two partial derivatives are bounded by one. The
strictly positive source densities and dominated differentiation give
the derivative of its integrated risk. Equivalently, differentiate
the source posterior envelope, whose response term has conditional
mean zero. The result is precisely THC3 at t=0. All full-tail terms
are integrable by THC8 and the smooth source-density bounds.

## 6. What changes if two horizons are observed jointly

For h_1!=h_2 at any common physical time, the pair (S_1,S_2) determines
the original phase by

    V=(S_2-S_1)/(h_2-h_1),
    X=(h_2 S_1-h_1 S_2)/(h_2-h_1).                      (THC16)

This is an invertible deterministic transformation of the actual law.
The original state coefficient q is therefore a known function of the
joint pair; no conditional coefficient/color covariance remains after
that observation. But at the source THC4 the same pair reveals I, so

    Risk(I | S_1,S_2)=0,                                (THC17)

whereas each separate Risk(I | S_i)>0 because both source densities
are strictly positive. More generally a near-bit spatial source
decoder bounds the joint source risk from ABOVE by its own small error.
Thus restoring the entire phase cannot retain the positive coarsened
source loss needed by the native risk argument for free.

The joint jump generator also acts only along

    (z_1,z_2) -> (z_1+h_1 w,z_2+h_2 w).

It is not a uniformly elliptic two-dimensional stable operator.
Replacing it by one would change the actual law.

## 7. Time-integrated bracket is real but not a density theorem

There is a positive genuine two-horizon statement. On an unstopped full
block J=[a,b], retain the compensated physical marks |w|<=r. Their
two outgoing martingales have predictable bracket bounded below by

    [2lambda r^(2-sigma)/(2-sigma)] G_J,
    G_J=integral_a^b (T_1-t,T_2-t) tensor
                                  (T_1-t,T_2-t)dt.       (THC18)

Let j=b-a and m=(T_1-(a+b)/2,T_2-(a+b)/2). Direct integration gives

    G_J=j m tensor m+(j^3/12)(1,1) tensor (1,1),
    det G_J=(T_2-T_1)^2 j^4/12>0.                      (THC19)

This is a pathwise predictable lower bound, not a statement about
conditional velocity fibers. The large original marks remain in the
actual process and need not have second moments.

TFO/earlier FTS gives an actual full-row law for which this block bound
holds while, at a focal T_1, S_1(T_1)=X_(T_1) lies on a spatial null
carrier. The joint terminal pair is then supported on B x R and is
singular in two dimensions. Hence positive integrated bracket for two
horizons cannot by itself justify a terminal density or Doeblin step.

## 8. Exact remaining native obligation

The construction refutes the universal sign repair based solely on
finitely many characteristic projections and a common original row.
It does not refute an estimate that uses the synchronized native
near-bit field, its full future work, a fixed old-source interval, and
the prescribed limiting order. Those premises are not present in the
initial-current calibration.

A useful two-horizon transfer would need a quantitatively paid relation
between the ACTUAL two posteriors or their continuation currents while
retaining a positive literal source loss. The separate projections leave
the coefficient current; the joint projection loses that source loss.
The time-integrated covariance in THC19 does not resolve either issue.
No Markov projection or independent-residual substitute is authorized by
the displayed identities.

## Exact sources and provenance

- The characteristic projection identity and its colored-row warning
  already appear in OCP, `../../2026-11-02-evening/copy_outgoing_projection_and_amplitude_debit.md`,
  blob `09b16b9a781399b531063b2a94ce28d4ff30ed41`, read in full.
- The full finite-proposal response and its continuation distinction
  were checked in FPR, `../../2026-11-02-evening/physical_finite_proposal_response.md`,
  blob `d521caf4f09e72250d16f80eea2f5ca6eb70a5e8`, read in full.
  THC's explicit finite-proposal construction is separate and its
  initial expansion never substitutes a frozen shift for a later future.
- TFO v1.1: `spatial_fixed_time_refresh_minorization_obstruction.md`,
  blob `2c661d07d3a1d3753fcc3ae0facc5486e2877924`.
- Earlier FTS: `../../2026-11-03-evening/comm_focal_terminal_spatial_singularity.md`,
  blob `cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`.

The aligned finite-horizon current construction THC4--15 and its actual
initial derivative are the new calculation. The characteristic transform
and old terminal-singularity mechanism are explicitly inherited.
