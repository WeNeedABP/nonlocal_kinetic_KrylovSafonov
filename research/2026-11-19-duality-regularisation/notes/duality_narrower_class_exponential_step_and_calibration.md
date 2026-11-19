# A narrower-class exponential step and its insufficient continuation calibration

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: exact auxiliary operator comparison plus a CONDITIONAL
communication step. The displayed quantitative scheme does not prove
continuation through arbitrary ellipticity ratios. This note records
why mere openness must not be mistaken for the unrestricted theorem.

## 1. Exact one-step operator inequality

Use the bounded nonnegative semiconcave field W and original source

    partial_t W+P^-_[ell,u]W<=S-R, R>=0,
    delta^2_(J_c w) W<=2K|w|^2,

with all fixed-stage, full-receiver and source-passage premises of
`duality_upper_reference_exponential_doob_source.md`, blob
`f703ca48fd31206e10fc6d41f8283c43878b4954`. Fix
`0<eta<u-ell` and put h=exp(-kappa W). Consider the NARROWER
reference class [ell+eta,u] and its maximal operator P^+.

At a mark pair write m=kappa delta^2 W/2 and
`z=delta^2 h/(2h)`. Jensen gives z>=exp(-m)-1.

If m<=0, then z>=0, so P^+ uses u and

    u z+u m>=u(exp(-m)-1+m)>=0.

If m>0 and z>=0, the pair contribution
`u z+ell m` is nonnegative. If m>0 and z<0, P^+ uses ell+eta and

    (ell+eta)z+ell m
       >=(ell+eta)(exp(-m)-1)+ell m.

The last scalar function is bounded below by

    -min(eta m,B_eta),
    B_eta=eta-ell log(1+eta/ell).                    (N1)

Consequently, with r=sigma/2 and a=1-r,

    (partial_t+P^+_[ell+eta,u])h/h
       >=kappa R-kappa S
          -C_(d,sigma)(eta kappa K)^r B_eta^a.       (N2)

For eta/ell<=1/2, B_eta is comparable to eta^2/ell, so the defect
has order

    C ell^(r-1) eta^(2-r)(kappa K)^r.                (N3)

The upper coefficient u has not been changed to ell+eta. It remains
available on positive h curvature. The small eta appears only on
the negative h-curvature branch, which is exactly the branch whose
size is controlled by upper semiconcavity of W.

## 2. A legal common reference selector

For one common UNION W, choose the even rounded maximizing row

    q_eps=u-(u-ell-eta)
       (delta^2 h)_-/sqrt((delta^2 h)_-^2+eps^2 h^2). (N4)

It lies in [ell+eta,u] and is independent of the immutable entrance
bit. Jensen and upper semiconcavity give

    (delta^2 h)_-/h<=2 min(kappa K|w|^2,1).

The loss in replacing P^+ by this row is therefore at most

    C h(kappa K)^r eps^a.                            (N5)

The full radial integration is the same exact min-power integral
as in the upper-reference note. The row has a finite deterministic
L1 distance from u at fixed eps>0 and fixed preterminal metric:

    u-q_eps<=C min(1,kappa K|w|^2/eps).

Thus it has the already proved finite-perturbation actual law and
occupation absolute continuity. The constant-upper rewrite and
fixed phase convolution pass N2--N5 on THIS fixed q_eps law. For
the lower submartingale inequality the positive hR reserve passes
by the same nonnegative Fatou argument; the finite perturbation
commutator tends uniformly to zero. No fresh q is chosen from
the mollified h.

The bounded Doob construction can now be made relative to this
common reference q_eps law. Its transformed row is generally
asymmetric, and its additional velocity drift must be retained
exactly as in the upper-reference companion. For an own zero
birth its path density is bounded by exp(A), where

    A<=int [kappa S
          +C eta^(2-r)(kappa K)^r
          +C eps^a(kappa K)^r]dt                    (N6)

in the small eta/ell range. The whole source, reserve and stopped
entropy budget also follows with this A. A true source residual,
guard contribution or metric derivative belongs in S or N6 and
cannot be omitted.

## 3. The conditional communication premise

Assume, as an ADDITIONAL input, that the narrower class has a
uniform same-row communication bound b>0 on the fixed horizon
and entrance compact used by the native construction: the two
endpoint laws of every common reference q_eps above have a
common submeasure of mass at least b, independently of eps and
of its base dependence. The present note does not prove that
premise for a new class.

Bounded likelihood gives for each entrance

    TV(Q_i,P_i)<=1-exp(-A)<=A.

Hence the actual transformed endpoint laws have common mass at
least b-2A. Here the same reference row and the same true endpoint
are used. No assertion about different independently selected
reference rows is substituted for the common-row premise.

For the established native low-colour geometry, suppose the height
threshold H and full original receiving gap gamma obey gamma>=cH.
Choose kappa H between two fixed positive constants, and a cap
M<=C H above the stopped height. Before a low sender exits, the
Doob jump multiplier is at most `u exp(kappa H)`, a fixed multiple
of u. The retained original receiving-gap reserve therefore pays
colour changes just as in the honest retention argument. The
stopped height/reserve budget A/kappa gives a total retention
loss bounded by C A, plus its explicitly retained classical and
region errors. Thus, under this communication premise, a choice

    A<c b                                                   (N7)

is a sufficient perturbative native contradiction criterion.

This explains what one step could use. It is not a proof that a
Hölder estimate automatically supplies the precise b premise with
a favorable dependence, nor that successive steps can reach an
arbitrary lower ellipticity endpoint.

## 4. What the present quantitative certificates actually allow

Consider the fixed-horizon parameter regime already used in the
native contact geometry. Write Q for its precision. Suppose its
proved bounds allow

    H comparable to log Q, gamma comparable to H,
    K<=C Q, S<=C,              Q sufficiently large. (N8)

These are the conditional geometric/source inputs for this
calibration, not a newly asserted theorem about arbitrary fields.
Put L=log Q and kappa comparable to 1/L. After choosing eps small
enough, N6 is certified by

    A<=C1/L+C2 eta^p exp(rL)/L^r,
    r=sigma/2 in (0,1), p=2-r>1.                    (N9)

The first term is the GENUINE material source. It cannot be
discarded because the initial native height happens to be zero.

To verify N7 using these displayed upper bounds, the first term
asks for L>=C/b. The second then asks for

    eta<=c (b L^r)^(1/p) exp(-rL/p).                (N10)

With L chosen comparable to 1/b, this supplies only a step of
the form

    eta_cert(b)=c b^((1-r)/p) exp(-C/b),             (N11)

up to fixed constants. This is a sufficient quantitative step
certified by N9; it is NOT an upper bound on what a better
mathematical argument might prove for the actual laws.

In particular this is not logarithmic dependence on the existing
communication constant. As b becomes small, the certified step
becomes extremely small. The superlinear eta power in N3 does
not, by itself, repair the source term C1/L.

## 5. Why openness is insufficient for full continuation

Even a hypothetical guarantee that every step preserves half the
previous communication constant would not solve the issue using
N11. Indeed, for b_n=b0*2^(-n),

    sum_n eta_cert(b_n)
       =c sum_n b_n^((1-r)/p)exp(-C/b_n)<infinity.   (N12)

The sum can be far smaller than the ellipticity interval one wants
to cross. This sequence is a calibration of what the current
certificate guarantees, not a claim about the unavoidable
deterioration of the true best constants.

A generic conversion from a backward Hölder/TV modulus is not an
automatic remedy. A bound `TV(P_z,P_z')<=C|z-z'|^alpha` only gives
a fixed local overlap at a capture radius of order
`(c/C)^(1/alpha)`. Even if an independent capture theorem had a
polynomial lower probability in that radius, its supplied global
b could be exponentially small in 1/alpha. Inserting that lower
certificate into N11 can give a double-exponential step. This
paragraph is conditional on such a capture theorem and does not
assert it from Hölder regularity alone.

Thus a complete homotopy needs an additional quantitative stability
statement preventing the communication constants from collapsing
too fast, or another argument ruling out accumulation at a positive
ellipticity endpoint. Neither is supplied by N1--N11. An open
proper subclass remains compatible with all the estimates above.

The repository already contains a small-contrast target theorem.
The present note is an exact narrower-class source interface and
a preservation of the unresolved quantitative continuation debt;
it is not new target coverage or an unrestricted proof.
