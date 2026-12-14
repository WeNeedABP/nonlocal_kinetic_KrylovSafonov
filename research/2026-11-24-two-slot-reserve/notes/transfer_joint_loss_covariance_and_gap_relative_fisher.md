# Joint-loss covariance identity and a gap-relative Fisher bound

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **GCB38**, version 1.
Status: proved positive-band covariance identity and gap-relative bound;
independent audit requested. No full rough-row current comparison or
annealing closure is asserted.

## 1. Exact inputs, scope and purpose

The exact one-hot Moreau functional is WCM38,
notes/transfer_weighted_carrier_moreau_exact_current_and_law.md,
907571e07a7901c9c772233e6f7481659d82c686. GEM38,
notes/reserve_one_hot_gap_entropy_and_influence_moments.md,
89dda5e0947580561628fca950defa862ca0d020, proves the nonnegative joint
loss and its Gaussian-noise moments. PKD38,
notes/reserve_one_hot_parameter_derivatives_and_noise_entropy.md,
9f06ff6f2bf7212fd538c4f03fc50f2335a59066, supplies the exact power and
penalty derivatives; its independent audit is
189d424cab813b405e3c4d6ba050df297ad9f666. These complete sources were
read. All paths are in research/2026-11-24-two-slot-reserve/.

The new observation is that the covariance derivative can be taken
in the JOINT nonnegative loss before using its Gaussian-noise moment.
Comparison with the usual power covariance formula identifies an
exact positive semidefinite matrix. The result removes the additive
pM remainder from the Fisher upper bound in GEM G11, without treating
the carrier as a new physical population.

For the derivative and matrix identity, initially assume compact tagged
source supports, positive nonempty color masses and a positive covariance
band. Work locally with p and k bounded away from zero. The eventual
inequality is uniform for 0<p<=1/4 and k>=1. Section 6 extends that
inequality to arbitrary finite tagged priors by truncation; it does not
silently assert unqualified covariance differentiability there.

## 2. Actual optimum and its nonnegative joint loss

Let nu0,nu1 be tagged finite measures with total phase prior nu and
mass M. Tags may overlap in phase; the observation ignores the tag.
Set

    P=K_Gamma nu, 0<p<=1/4, m=2/p, k>=1,
    t0=k/(k+1), c=1/t0, s_i=t0 b_i, 0<b_i<=1,
    R_i=K_Gamma(b_i^m nu_i)/P,
    R_(o,i)=t0^m R_i, f_i(y)=R_(o,i)(y)^(p/2).

The sources s_i and output decisions f_i are the ACTUAL joint optimum
of WCM's one-hot functional. Empty tags are omitted. At source tag i
its joint gap loss is

    ell_i(z,y)=c[(1-p)sum_j f_j(y)^2
             +p s_i(z)^m f_i(y)^(2-m)+k(1-s_i(z))^2]-1.       (C1)

Weighted Young gives
(1-p)f_i^2+p s_i^m f_i^(2-m)>=s_i^2; the remaining output terms
are nonnegative. Since min_s c[s^2+k(1-s)^2]=1, the joint loss is
nonnegative for EVERY admissible pair of source/output decisions,
not only at the optimum. Therefore the exact optimized gap is

    Z=Q_car-M=inf_(s,f)sum_i int nu_i(dz)K_Gamma(y-z)
                                                  ell_i(z,y)dy,
    Z=sum_i int nu_i K_Gamma ell_i, 0<=Z<=M.                  (C2)

The infimum in the first line uses the explicit expression (C1), with
its variables s,f. The second line is its value at the actual optimum.

Define the standard Gaussian noise and the loss-weighted second moment

    xi=Gamma^(-1/2)(y-z),
    M_ell=sum_i int nu_i K_Gamma ell_i xi tensor xi,
    W2=tr M_ell=sum_i int nu_i K_Gamma ell_i |xi|^2.            (C3)

GEM proves, with g_i=R_i^p and E=sum_i int P g_i(-log g_i),

    E<=10 Z log(eM/Z),
    W2<=4Z log[2(k+2)M/Z]+8t0(1-p)E+2nZ log2.                (C4)

Zero gap is interpreted by continuity. No source-position moment is
required for these noise-moment bounds.

## 3. Differentiate the Gaussian at the fixed joint optimum

Let B be ANY symmetric covariance variation matrix. The Gaussian
identity is

    D_Gamma K_Gamma(y-z)[B]
      =(K_Gamma/2){xi^T Gamma^(-1/2)B Gamma^(-1/2)xi
                                      -tr(Gamma^(-1)B)}.

The joint envelope derivative at the actual optimum consequently is

    D_Gamma Z[B]
      =(1/2)tr{Gamma^(-1/2)B Gamma^(-1/2)(M_ell-Z I_n)}.      (C5)

The source and output decisions are frozen in this explicit derivative;
their first variations cancel by the joint variational equations. The
baseline M is fixed, so its covariance derivative is zero. The trace
term -Z I_n in (C5) is essential and has not been dropped.

Here is sufficient justification in the declared derivative scope.
At fixed compact tagged supports, positive color masses and local
positive parameter bands, the actual colored masses stay positive by
the one-hot constant trial and strict source convexity. Canonical source
values are positive and uniformly bounded away from zero on the source
compacts. Positive colored mass in those compacts gives uniform upper
and lower bounds for the colored/base Gaussian ratio of the form
C exp(+/-C|y|) on a slightly smaller parameter neighborhood. Hence the
fixed and nearby optimized joint losses, and their explicit covariance
derivatives, are dominated by a Gaussian times exp(C|y|) times a
polynomial. This is integrable uniformly in that neighborhood.

Uniqueness and the usual relaxed-graph positive-band continuity of WCM
therefore allow the two-sided envelope comparison with old and new
optimal decisions. The displayed Gaussian domination passes the
explicit difference quotients. Thus (C5) is a genuine derivative,
not merely an upper derivative obtained from one trial source. No
singular-p or zero-age differentiation is being assumed.

## 4. The exact matrix is positive semidefinite

The SAME covariance derivative also has WCM's ordinary optimized-power
formula. Define its normalized full Fisher matrix

    I_Gamma=c p(1-p)sum_i int P R_(o,i)^p
       [Gamma^(1/2)grad log R_(o,i)] tensor
       [Gamma^(1/2)grad log R_(o,i)].                         (C6)

It satisfies

    D_Gamma Z[B]
        =(1/2)tr[Gamma^(-1/2)B Gamma^(-1/2) I_Gamma].

Comparing with (C5) for all symmetric B proves the EXACT identity

    M_ell-Z I_n=I_Gamma>=0,
    W2-nZ=tr I_Gamma>=0.                                    (C7)

Thus the centered noise moment is positive semidefinite at the actual
optimum. Mere nonnegativity of an arbitrary joint loss would not imply
this; the optimized-power covariance identity is used essentially.

For a physical linear map L, write

    V_car(L)=c p(1-p)sum_i int P R_(o,i)^p
                                      |L^T grad log R_(o,i)|^2,
    kappa^2=||Gamma^(-1/2)L||_op^2.

Then (C7) gives

    V_car(L)
      =tr[Gamma^(-1/2)LL^T Gamma^(-1/2) I_Gamma]
      <=kappa^2(W2-nZ)
      <=C_n kappa^2 Z log[e(k+2)M/Z].                         (C8)

For example C_n=90+2n is a safe constant from (C4); its exact value
is not important. There is NO additive pM term in (C8).
At Z=0, the right side and Fisher are both zero.

This bound controls the literal ACTUAL output Fisher. It is not the
source-influence gradient energy of GEM G19. It also does not compare
a full stable physical current with this Fisher.

## 5. Both covariance signs and the full Gaussian copy

Put B_tilde=Gamma^(-1/2)B Gamma^(-1/2). From (C5)--(C7),

    (lambda_min(B_tilde)/2)(W2-nZ)
        <=D_Gamma Z[B]
        <=(lambda_max(B_tilde)/2)(W2-nZ).                    (C9)

This holds for arbitrary symmetric B, including indefinite variations.
In particular

    |D_Gamma Z[B]|
       <=(1/2)||B_tilde||_op (W2-nZ).                       (C10)

If B>=0, the derivative is nonnegative; if B<=0, it is nonpositive.
For a decreasing observer covariance Gamma'(t)<=0 the positive copy
subtracted in the time current is EXACTLY

    Copy=(1/2)tr[D_t I_Gamma],
    D_t=Gamma^(-1/2)(-Gamma')Gamma^(-1/2)>=0.                 (C11)

Consequently

    0<=Copy<=(1/2)||D_t||_op(W2-nZ)
       <=C_n ||D_t||_op Z log[e(k+2)M/Z].                    (C12)

The negative trace contribution from the Gaussian derivative is retained
in W2-nZ. This is a gap-relative copy estimate with no independent mass
clock. The multiplier ||D_t|| is still the ACTUAL covariance contraction
rate. If it is comparable to 1/(T-t), (C12) still has that singular
clock and a logarithm of the gap. No endpoint contradiction follows
without further quantitative work.

## 6. The Fisher inequality extends to any finite tagged prior

For this section p,k,Gamma are fixed, with p>0. Let nu_i^R be the
restriction of each original tag to the ball of radius R. For all
sufficiently large R every original nonempty tag stays nonempty.
Let M_R,Z_R and the optimized Fisher refer to this compact tagged
problem. The deleted total mass tends to zero.

Because the joint gap loss is nonnegative for every trial pair,
Z_R<=Z. Conversely, extend the old compact problem's output optimizer
to the full source and use its canonical source decision at every
inserted phase. WCM's global insertion gap is between 0 and 6k-1.
This trial gives

    0<=Z-Z_R<=(6k-1)(M-M_R).                                (C13)

In particular Z_R tends to Z, with M_R tending to M. This argument
also establishes the needed compact-truncation value continuity
without a source moment or a derivative of a measure path.

The relaxed-graph source compactness/uniqueness argument of WCM now
shows that the compact optimal colored measures converge weakly to
the actual colored measures of nu. Total masses are tight because
s_i<=t0 and nu^R<=nu. Positive tag masses give positive optimized
colored masses at fixed p,k; the limit cannot be a zero colored slot.
Gaussian convolution and its first derivatives therefore converge
locally uniformly. Ratios and score integrands converge on compact
output sets, where P and the nonempty colored outputs are positive.

The Fisher integrand is nonnegative. Apply Fatou first on any compact
output set and then exhaust the output space. The compact inequality
(C8) and (C13) give for the original finite prior

    V_car(L)<=C_n kappa^2 Z log[e(k+2)M/Z].                   (C14)

The constants are uniform for 0<p<=1/4 and k>=1, so this extension
supplies the same uniform bound for all finite priors. It does not
assert equality of loss moments under truncation or a new unqualified
covariance differentiation theorem. Whenever the literal covariance
identity is justified on an actual history, (C14) bounds its copy.

## 7. Changing p while Gamma=p Sigma retains an unfavorable term

The isotropic identity following from (C5)--(C7) is

    D_Gamma Z[Gamma]=(W2-nZ)/2.                              (C15)

For a varying observer Gamma(t)=p(t)Sigma(t), its covariance derivative
splits exactly into p Sigma' and p' Sigma. The latter contributes

    [p'(t)/(2p(t))](W2-nZ).                                 (C16)

Thus when p'<0 this term is nonpositive. It must be retained along
with PKD's favorable fixed-covariance power term -t0 p' T_source.
In the common positive-band scope the entire parameter contribution is

    -t0 p' T_source
    +k'{Z/[k(k+1)]+t0 T2}
    +(1/2)tr[ Sigma^(-1/2)Sigma' Sigma^(-1/2) I_Gamma ]
    +[p'/(2p)](W2-nZ),                                    (C17)

where T2=int(1-b)^2dnu. All quantities are from the same actual optimum.
The original physical/current/material/death terms are additional to
(C17), according to whether the carrier is algebraic WCM or a genuine
stopped one-hot population. They have not disappeared in this formula.

In particular there is no proved sign here for

    t0 T_source-(W2-nZ)/(2p).

The fixed-covariance derivative cannot by itself justify discarding the
last term of (C17). Conversely, the absence of pM in (C12)--(C14) is a
real improvement and does not require changing p or the physical law.

## 8. Remaining mathematical obligation

The new exact facts are the centered joint-loss covariance matrix (C7),
the gap-relative Fisher and copy bounds (C8),(C12),(C14), and the full
signed parameter bookkeeping (C17). They use original tagged carrier
measures and the actual variational decisions, with every Gaussian
output tail retained. No independent posterior law is evolved.

The next issue is a complete stable receiving-current lower bound in
terms of the SAME available gap or conditional entropy, under the actual
source constraints and true receivers. The canonical source at a receiver
can change, and an infimum of Gaussian convolutions is not automatically
a supersolution. Neither (C7) nor the entropy moment alone pays that
physical adaptation. Stopped deaths, native fine-age arithmetic and any
parameter schedule remain separate conditions. The exact kinetic
regularity target is unresolved.
