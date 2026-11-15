# A parent-normalized reference kernel and its exact critical clock

Date: 2026-11-15 UTC. Author: /root.
Abbreviation: **PNR**, version 1.
Status: auxiliary construction, uniform estimates and exact current;
independent audit requested. The signed terminal reaction remains open.

The infinite-age reference can be normalized separately at every
original parent velocity. This preserves the original g-weighted parent
mass exactly. The normalizing denominator has uniformly controlled
velocity derivatives; its actual age derivative is bounded by a
coefficient-one logarithmic clock with an explicit exponential-integral
integrating factor. Thus normalization is possible without losing the
native fine budget or the complete physical-current payment. It does
not remove the remaining terminal reaction.

## 1. Exact setup and a finite Markov observation row

Let d>=1, 0<sigma<2, and let p_a be the full isotropic stable density
with `partial_a p_a=L_0 p_a`. Keep the exact reference kernel

    K_a(y)=int_a^infinity p_b(y) db/b,

with RKP1--3 and `div_y(y K_a)=sigma p_a`. Fix

    g(v)=<v>^(-d-sigma),
    k(w)=exp(-<w>^beta),       0<beta<1.

Harmless fixed positive ground normalizations may be included. For
0<a<=a_max define

    Z_a(v)=int K_a(W-v) k(W)dW,
    b_a(v)=g(v)/Z_a(v),
    Pi_a(v,dW)=K_a(W-v)k(W)dW/Z_a(v).                 (PNR1)

Pi_a is a probability kernel in W for every v. No claim is made that
Pi_a forms a semigroup in a. Z_a is finite by IRA5, positive, and
`Z_a(v)<=C[1+log_+(1/a)]`. Its dependence on v is retained everywhere.

Let M_t be the SAME original first-product population from IRA/JBP,
with its original full even row q and immutable bit I. Define, with
`a=A tau`, fixed structural A>=1, and fixed independent Gaussian Z,

    W ~ Pi_(A tau)(V,dW),
    F=X+tau W+epsilon Z,
    E_Nhat Phi=E_(M_t,Z) g(V)int Pi_(A tau)(V,dW)Phi(F,I).
                                                               (PNR2)

There is no output weight and no external 1/z in this experiment.
Use only its own posterior `u(F)=E_Nhat[I|F]`, and let

    Rhat=E_Nhat (I-u(F))^2.

In particular

    Nhat(1)=int g(V)dM_t.                               (PNR3)

This is a parameterized observation of the unchanged physical law,
not a replacement physical process.

## 2. Uniform ground regularity and full receiver moments

The first two relative derivatives of k are bounded. Differentiating
`Z_a(v)=int K_a(y)k(v+y)dy` therefore gives

    |D^j Z_a(v)|<=C_j Z_a(v),       j=1,2.             (PNR4)

Differentiation under the integral is justified by this same positive
domination. On `|W|<=1`, RKP1 gives

    Z_a(v)>=c_(a_max)<v>^(-d).                         (PNR5)

Consequently b_a is bounded uniformly for 0<a<=a_max, and has uniformly
bounded first two logarithmic derivatives and uniformly comparable
bounded translations. Indeed `b_a(v)<=C<v>^(-sigma)`, and (PNR4)
combined with the corresponding bounds for g proves the derivative
statements. These are exactly the ground conditions used in RKP4;
the original Student tail power is not required by that pointwise proof.

For every fixed p>0 there is C_p, uniform in a and v, such that

    int |W|^p Pi_a(v,dW)<=C_p <v>^p.                  (PNR6)

On `|W|<=2<v>` the estimate follows directly from probability mass
one. On its complement `|W-v|>=|W|/2>=1`, and RKP1 bounds the
unnormalized p-moment by

    C int_(|W|>2<v>) |W|^(p-d)exp(-<W>^beta)dW
                                      <=C_p exp(-c_p<v>^beta).

Division by (PNR5) costs only `<v>^d`. This is bounded by a constant
times `<v>^p`, proving (PNR6) with all receiver tails present.

In particular, for `0<p<=1` and a finite original population of bounded
mass,

    E_Nhat |F-X|^p <=C_p(tau^p+epsilon^p),             (PNR7)

because `g(v)<v>^p` is bounded. No unweighted velocity moment of M_t
has been assumed. In fact the same argument gives uniform weighted W
moments up to any p<=d+sigma, which will also justify first-moment
cutoff errors below.

## 3. A sharp normalization-rate bound with an explicit clock

There is a fixed C_k>0 such that

    L_0 k>=-C_k k.                                    (PNR8)

For marks of size at most one, use the paired second difference and
the bounded relative first two derivatives of k. For larger marks,
discard only the positive incoming part and keep the finite original
outgoing rate. This proves the pointwise inequality. The bounded C^2
function k has a bounded full stable generator, so semigroup
differentiation is legitimate. The derivative of
`exp(C_k t)P_t k` is nonnegative. Applying P_a to the resulting positive
inequality gives, for b>=a,

    P_b k(v)>=exp[-C_k(b-a)]P_a k(v).                 (PNR9)

Define the actual parent rate and its deterministic lower denominator

    r_a(v)=P_a k(v)/Z_a(v),
    ell(a)=int_a^infinity exp[-C_k(b-a)] db/b.

Then

    0<r_a(v)<=1/ell(a),
    partial_a log Z_a(v)=-r_a(v)/a.                  (PNR10)

The first bound follows by integrating (PNR9), without replacing the
parent-dependent denominator by its value at any selected velocity.
The second is the exact lower-age derivative of Z_a.

Let

    omega_0(tau)=int_(A tau)^infinity exp(-C_k b) db/b
                =exp(-C_k A tau)ell(A tau)>0.

Direct differentiation proves

    omega_0'(tau)/omega_0(tau)
                         =-1/[tau ell(A tau)].         (PNR11)

Moreover `omega_0(tau)=log(1/tau)+O_(A,C_k)(1)` as tau decreases to
zero. This follows by splitting the defining integral at b=1;
`(exp(-C_k b)-1)/b` is integrable near zero. Thus the actual
normalization admits the same coefficient-one critical logarithmic
integrating factor. There is no small-contrast assumption in (PNR10).

## 4. Genuine source and native fine budget

At a literal product birth, the conditional output density at x is

    tau^(-d) E_Z k(W)int r_0(v)g(v)K_(A tau)(W-v)/Z_(A tau)(v)dv,
    W=(F-x-epsilon Z)/tau.                             (PNR12)

The original birth strip is separated from the terminal horizon
interval, so tau there lies in one fixed compact interval bounded
away from zero. Restrict `|Z|<=1` and v to a fixed ball. On retained
compact x and F sets, all factors in (PNR12) are bounded above and
below by positive structural constants; the upper bound for Z_a
from Section 1 applies on that fixed age strip. The same original
two-color source masses therefore give a predictor-uniform positive
source loss after integration over the genuine source strip and
allowed horizons. The constant may depend on the fixed A and k,
never on the native index or fine floor.

For the fine upper budget, the original sharp spatial decoder's bad
parent contribution is integrated against EXACTLY `g(V)dM_t`, by
(PNR3). Its displacement contribution has the same positive-power
bound as IRA6/JBP17, by (PNR7). Thus the unchanged separated-level
classifier and horizon-to-physical-time layer cake used in those
proofs yield

    int_(z_0)^M int_(T_-)^(T_+) Rhat(T,exp(-z))dT dz
                             <=C_fine+o_j(1),          (PNR13)

for fixed finite M, `epsilon<=exp(-M)`, `M<=c_f/alpha`, in the same
prescribed native order. The latent normalizer does not insert any
new parent weight or a growing fine-range constant. The assertion
uses the inherited native decoder hypotheses; it is not a fine-budget
theorem for arbitrary unrelated colored priors.

One also retains qualitative SAME-field receiving replacement at
each fixed positive floor. On compact V,W the new receiver density
is bounded by a fixed multiple of the original product-channel
receiver density used in IRA10. The native same-field receiving
budget therefore tends to zero there. The large-V contribution is
at most `C R^(-d-sigma)M_t(1)` by (PNR3), and the large-W contribution
is at most `C R^(-p)M_t(1)` by (PNR6), for a fixed admissible p>0.
Take the native limit with compacts fixed, then increase the compacts.
This is a native-vanishing replacement, not a new uniform linear
receiving-curvature estimate. The proof does not transfer a spatial
derivative to a receiving point.

## 5. Exact current with every normalizer term retained

Take `t=T-tau` and the experiment (PNR2). Write `Y=W-V` and define
the SAME-posterior quantities

    Lhat_a=E_(M_t,Z)int b_a(V)p_a(Y)k(W)(I-u(F))^2dW,

    Dhat_k=E_Nhat[Y.dot grad log k(W)(I-u(F))^2],

    Nhat_a=E_Nhat[r_a(V)(I-u(F))^2].                   (PNR14)

All three are unnormalized finite masses; no external 1/z is present.
Let Shat be the literal birth loss with M_t replaced by its original
product source. Let Jhat be the full reverse physical current with
the frozen ground

    G_a(v;y)=b_a(v)k(v+y),

the reference y held fixed in each physical jump, and the actual output
shift `F -> F+tau w`. The physical coefficient q is frozen at its
ORIGINAL sender. The same receiving change of variables as RKP7 gives

    Jhat=-E_(M_t,Z)int k(W)(I-u(F))^2
                   L_q^v[b_a(v)K_a(W-v)]_(v=V)dW.      (PNR15)

The complete actual characteristic identity is

    partial_tau Rhat
      =Jhat-Shat+Nhat_a/tau
                 -(sigma+1)Lhat_a/tau-Dhat_k/tau.      (PNR16)

Here the exact derivative of b_(A tau) is
`partial_tau b_(A tau)=b_(A tau)r_(A tau)/tau`, producing Nhat_a.
The moving lower age gives `-Lhat_a/tau`; reference ballistic
integration by parts gives `-sigma Lhat_a/tau-Dhat_k/tau`. There is
no derivative of q, and no normalizer term has been folded into an
assumed constant.

At positive floors all first output scores are bounded as in LFT.
(PNR6) pays the ballistic W terms, and `|V|g(V)` is bounded. For
the full large physical receivers, their total observed weight is
exactly g at the receiving velocity, since

    b_a(V+w)int K_a(W-V-w)k(W)dW=g(V+w).

Its integral against the finite large-mark measure is bounded using
the original Student receiving bound. Small physical marks use the
uniform relative derivatives in (PNR4)--(PNR5). Thus the finite-cutoff
derivation and full-tail passage retain the actual physical current.

## 6. Complete physical payment survives the changed observation

Apply RKP4 to the uniformly admissible ground b_a from Section 2,
with a frozen during each physical action. It gives

    Jhat<=C_0 Rhat+(C_1/a)Lhat_a.                     (PNR17)

The constants are uniform for `0<a<=A H`. Splitting off the same
constant physical core as RKR, with the SAME new posterior throughout,
also gives

    Jhat<=C_0 Rhat+(C_1/a)Lhat_a
                  -c_sm Dhat_sm-c_lg Rhat_lg.         (PNR18)

The forms here use `G_a(v+w;y)/G_a(v;y)` and all original receivers;
they are not the old IRA forms with its different posterior. The
retained coefficients can be `lambda_0/(4Lambda_0)` and
`lambda_0/(2Lambda_0)` as in RKR. The uniform bounded-translation
and derivative properties, not a false assertion `b_a<=C g`, justify
this application.

Fix A large enough that `C_1/A<=(sigma+1)/2`. Together with (PNR10)
and (PNR16), this proves

    partial_tau Rhat
      <=C_0 Rhat-Shat+Rhat/[tau ell(A tau)]
        -(sigma+1)Lhat_a/(2tau)
        -c_sm Dhat_sm-c_lg Rhat_lg-Dhat_k/tau.          (PNR19)

The constants in the physical proof depend on the uniform relative
ground bounds, which are independent of A. Its fixed-prefix legality
and compact source constants may depend on A. Thus choosing A here is
not a circular request to dominate an uncontrolled A-dependent C_1.

Multiplication by `omega_0(tau)exp[-(C_0+C_2)tau]` cancels the
critical normalizer clock exactly at the level of this upper bound.
A signed estimate paying `-Dhat_k/tau` by the retained half-face,
physical forms, `C_2 Rhat`, and a native-vanishing error would again
force a `c/log(1/tau)` fine lower bound, contradicting (PNR13) after
the original finite-prefix/native order. That signed estimate is OPEN.

## 7. What changed, and what remains

The construction has exact parent mass, uniform reference moments
under the original g weighting, a uniformly admissible physical ground,
and an explicit critical clock for the latent normalizer. All old
physical and reference tails are present. The observation and posterior
are new, so estimates involving the old IRA posterior are not imported.

The terminal dilation is still present in (PNR16). It cannot be removed
by saying the reference row has total mass one: that cancellation holds
only for a test constant in the output, while the actual posterior loss
varies with F. For a fixed parent and constant loss, the identity
`int K_a(Y)Y.dot grad k(W)dW=-sigma P_a k(V)` indeed cancels the
reference mass derivative; this is a consistency check, not a signed
risk estimate. No target resolution or unconditional new regularity
theorem is claimed.

Next action: test the centered, mass-conservative reference flux in
(PNR16) against the SAME native spatial/velocity field, or use the
Markov-row form to construct a paid two-time calibration. Keep the
normalizer derivative and the changed physical receiving ratios.

## Exact sources and provenance

- IRA: `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`, full construction,
  native fine/source interfaces and the original characteristic terms.
- RKP: `d2e192bdf1acc218c770f314434f07260a7b53a8`, especially its
  explicitly general ground hypotheses and full-current transfer.
- RKR: `bab46f6afa2c623590d1bcb012530cd2bbad71a4`, exact retained-core
  algebra and the distinction between a bound and a closing premise.
- RFM: `1951095a5668be709884e1e06e2d21cfcbed7d55`, legality of h=1.
- JBP: `8435117a14ed78899841d99957ccb64c3d01d5e1`, source density and
  the exact native separated-level classifier hypotheses in JBP17.
- LFT v1: `5b3979cf091ec0a29cfd6c6c19b10036bfb16e1d`, fixed-time
  lag conventions and real transport terms.

The normalizer estimates, exponential-integral clock and complete
normalized current were derived here. /root/lag_flux independently
suggested testing this latent normalization while root was considering
it; no audit of the assembled theorem has yet been completed.
