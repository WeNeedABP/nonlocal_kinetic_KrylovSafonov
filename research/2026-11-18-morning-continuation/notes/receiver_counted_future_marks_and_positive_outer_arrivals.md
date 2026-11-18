# Matched outer observation marks debit a remaining failure slot

18 November 2026. CFR29 v1. A declared independent marked observer removes the negative incoming-rate difficulty in DMC29 on a complete prescribed exterior subchannel. The actual original paths, true failures and impact phases are still used. Its inner-current estimate is a separate question.

Use OTR29's original qth-failure subpopulations y_j at a common physical time f, setting y_j=0 for j<=0. Fix an absolute future observation horizon T and its independent additive reference Poisson channel with physical mark map D_s w=(-s w,w) in the free chart. Write m_s(w) for the deterministic timestamp-dependent multiplier <=m_max<lambda in the reference, with full stable measure nu(dw). This can be TKH29's exponential channel or LTH29's sum of channels. All copies have independent auxiliary noises conditional on the physical trajectories. Designate a deterministic even set A_s of marks to be counted in each moving block. Require its total reference count on [f,T] finite, including any positive-floor limiting terminal interval. For h=T-s<=1 one example is
$$
 A_s=\{|w|>L(z)h^{1/\sigma}\},\qquad z=\sigma^{-1}\log(1/h),
$$
with L>=1 increasing so that the standardized reference tail above L(z) is integrable in dz. A polynomially increasing L suffices for either stated tempered channel. The k-block mean is the sum of the actual reference intensities. The size of L can make the total count mean as small as required on a prescribed strip for fixed k.

Denote by K_n(f,T) the *unnormalized* distribution of the full independent future additive observation displacement together with the event that exactly n counted reference marks occur among its blocks. All uncounted and counted marks contribute their real displacement. Write K_n=0 for n<0 and let K=sum_n K_n. Define the displayed rare population by the original simulation rule
$$
 Y_j=\sum_{n\ge0} K_n*y_{j-n}.                                       \tag{1}
$$
Equivalently a tuple is retained when the number of its already failed original paths plus the number of counted future observation marks is strictly less than j. No observer mark is identified with a true original jump. The dominant full law x uses the ordinary full K and no count restriction. Both distributions have the same true physical jump directions, and the observer is not normalized after selection.

For a finite symmetric counted mark channel the leading-interval independent increment calculation gives, in the derivative as f increases at fixed T, the signed reference contribution to Y_j
$$
 -m_f(w)\,\tau_{D_fw}Y_{j-1} + m_f(w)Y_j,                           \tag{2}
$$
per dnu df in that block. Indeed an observed counted mark consumes one of the n future marks, so its shifted term in -partial_f K_n uses K_(n-1); the outgoing term uses K_n. Summing against y_(j-n) proves (2). Uncounted marks use the ordinary same-index translation with their conventional symmetric small compensation. A rigorous derivation can first fix positive floors and finite mark annuli, then use independent Poisson series and the actual finite total count. The same result holds for a deterministic time-dependent marking probability by splitting two independent channels and applying (2) only to the counted one.

On the actual physical mark w in A_f, every original y_(j-n-1) history survives inside y_(j-n) after the mark, since at most one individual original path fails for the first time. Thus the genuinely retained physical arriving density from the sender (before translation) is at least lambda sum_n K_n*y_(j-n-1)=lambda Y_(j-1). Its outgoing density is a conditional coefficient in [lambda,Lambda] times Y_j. Combining with (2), the net positive arrival sent from this same point is at least
$$
               (\lambda-m_f(w))Y_{j-1}.                              \tag{3}
$$
This treats the original qth marked deletion jointly with its own full physical gain and the compatible reference subtraction. A physical marked recipient is still its actual phase plus its own independent observation displacement. The dominant full density has a=b_0-m_f in [lambda-m_max,Lambda] for its actual observed outgoing and incoming rates at its sender. In particular no unverified lower bound on the unaugmented qth retained fraction is used.

For a positive Y_(j-1), let L_j=int x log(Y_j/x). At every counted w the exact directed logarithmic current is x[a log s+b_in/s-b_out], with s=(Y_j'/x')/(Y_j/x), b_out<=Lambda and b_in>=(lambda-m_max)Y_(j-1)/Y_j. Both statements are at the actual sender. By the DMC29 minimization its lower is -C x[1+log(Y_j/Y_(j-1))]. Therefore the neighboring-j integral and telescoping bound (5) in DMC29 now apply also to this genuinely *subtracted* outer matched reference channel, on these augmented populations and its phase-independent shell. The lower (3), and not b_in<=b_out, is what this logarithmic bound requires. It makes no assertion at a zero-mass cap.

The complete Y_j is a submeasure of K*y_j. Hence every unconditional ordinary honest fine decision bound valid for the original y_j and full K remains an upper bound for its unnormalized mistake mass here, despite the count/observation dependence. Its total mass can be bounded below by the probability of fewer than j_0 permitted original failures and fewer than j-j_0+1 permitted virtual counts, or simply by exp(-mean count)|y_j|, using the independent event of no counted reference mark. At a fixed positive coarse age, a cutoff containing all sufficiently small reference jumps has an everywhere-positive displacement density contribution on fixed compacts: one may use sufficiently many smooth small packet marks in each of two separated timestamp intervals and retain the remaining noise in a fixed ball, or keep an independent unlimited smoothing channel and explicitly charge its own derivative.

In particular it is incorrect to import TKH29's uniform global small-shift likelihood ratio separately for each K_n solely because their sum K satisfies it. If all sufficiently large marks have been counted, the n=0 law can have only bounded standardized jumps. No uniform small-shift score for all cap slices or for the unresolved inner marked-source projection is concluded here. All truly continuous original removals and any uncounted auxiliary term remain in a complete signed comparison.

Sources: OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, review d5190ba9f2d942112d2587b01f9521da192aff58; DMC29 v1 44c754299ea1f3ecfe83ebd434d2c5b3496d600c, review b1ccde890e59ce9226c340e8f6daac8a2e2e8b90; TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49 and LTH29 v1 6679b3c62d035ba8a828de4850313dcc88c04ddd, the latter with review 7900ef4f9b36e509e1f1415c4c955c8bde816f6c. The counted future-observer construction (1)-(3) is additional to these inputs.
