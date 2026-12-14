# Stress review of Pairing opposite translations

## CANDIDATE_VERSION

I checked the following files relative to `research/2026-12-13-explicit/`. The hashes below were recomputed locally.

| File | Git blob | SHA-256 |
|---|---|---|
| `proof/pairing.tex` | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` | `71720e33a1ef905c19bfe5f181b65b2266d0d288c45242b3d96e43a05e1ba6a9` |
| `code/verify_pairing.py` | `fdc23f9e5a5b131543c158c281952738aa06b741` | `e08d61b1070f3e0418a4dc26b73ee02bb3a54eadb749d75a9275ac0be32fa4ec` |

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

I am a Codex subagent in the author's session. I read the target in `audit_packet.md`, the two frozen files, the full covariance paper and the relevant hypotheses of the earlier overlap theorem. I ran the supplied verifier and independently constructed the polynomial by exact rational convolution in a separate in-memory Python calculation. I then consulted earlier stress reviews to check the provenance of the inherited arguments. This is a mathematical review with exact arithmetic checks. There was no external referee or proof assistant.

## SCOPE_CHECKED_AND_NOT_CHECKED

I checked the new sufficient condition in every dimension, including equality, the Gaussian and small-mark inputs, the sign and normalization of all integrals, the full rational certificate and the use of the resulting strict inequality in the remaining covariance argument. I used the previously reviewed implication from recorded overlap in [O], Theorem 1, after checking its assumptions. I did not reprove [O], examine the separate directional theorem, assess optimality, authenticate a standalone launch file or check PDF rendering.

## VERDICT

NO_GAP_FOUND

## ISSUES

No material issue found. The result is a sufficient region for each fixed tuple. It includes the boundary $s(6R-5)=4$. It does not settle the unrestricted parameter problem or give constants uniform as $s$ approaches zero or one.

## MOST_FRAGILE_STEP_RECONSTRUCTED

**Contact and pairing.** Write $r_v^2=(C^{-1})_{22}$. Adding $y/r_v^2$ to the velocity covariance entry gives determinant ratio $1+y$ for $y>-1$. At an individual maximum, contact on both sides of zero gives $H\le h$, $\mathbb E U=k$, and $\mathbb E U^2\le k(k+1)$. The unit convolution $m$ is nonnegative. Gaussian averaging gives mean inner product $H(y)$ with one translate and mean square $A=3/2-2H(y)+H(4y)/2$ for the centered pair. For fixed $w$, changing variables in the second term of the triangle inequality gives
$$
\int m|D|\le\tfrac12\int(m+\tau_w m)|m-\tau_wm|.
$$
After averaging over $w$, Cauchy–Schwarz gives $\sqrt{1-H(y)^2}$, since the squared norms are $2\pm2H(y)$. The left average is $2P+l$. Thus $\sqrt{1-z}\le1-z/2$ gives $4P\le2H-H^2$. This uses translation of the unweighted function only. The multiplier at a sender never has to equal the multiplier at the receiver.

**Large marks and the scale errors.** For $y\ge T$ one has $A\ge7/10>25/36$, so $aA+1/a$ increases for $a\ge c$. At $a=c$, subtracting $2H-H^2$ from the tangent leaves $19/30-2cH+H^2+cH(4y)/2$. Replacing the first $H$ terms by the corresponding expressions in $h$ gains $(2c-H-h)\delta\ge(2c-2)\delta$. The last term loses $c\delta(4y)/2$. Since $4^{-k}\ge1/\sqrt2>707/1000$, the remaining quadratic is bounded below at $y^{-k}$ by monotonicity on $[0,2/5]$. The integrated error from $I=B_0+\int\delta\,d\nu$ and the subtracted tail is exactly
$$
\left(2c-2-\tfrac c2 4^s\right)\int_0^T\delta\,d\nu
 -\tfrac c2 4^s\int_T^{4T}\delta\,d\nu\le0.
$$
The factor $4^s$ comes from $z=4y$ in the tail integral. No pointwise comparison of the two deficits is required.

**Small marks.** I checked the quadratic rotation estimate of the covariance paper. The angular comparison has ratio at least $1-2/\pi$ by the minimum at zero, with derivative of $I(x)$ equal to $(1-2/\pi)x$ for $0<x<1$ and pointwise monotonicity beyond one. The compared quadratics have covariance half their variance, and their absolute values have nonnegative covariance by conditioning on a common Gaussian component. The resulting variance bound and the mean-square ratio $1/3$ give $\rho_0^2=(2+2/\pi)/3$. Contact at $-0.9$ bounds the fourth moment by $(4/(0.9e))^4 10^{1/4}<14$. The Fourier Taylor remainder therefore costs at most $7y^2$ in joint norm, hence at most $28y^2$ in the tangent correction. Since $1-\rho_0^2>1/9$, the conservative margin $1/[9(b+ch)]-28h-7/100$ equals $535043/421908750>0$ at the new $c$. The ranges of both corrections are disjoint.

**Integration.** Near zero $l\le ky$ and $A=O(y^2)$ by the second moment. At infinity the terms are bounded. For $q(y)=H(y)-1+ky$ one has $0\le q\le h_y-1+ky$ and $A=q(4y)/2-2q(y)$. Integrating $q$ against $y^{-2-s}dy$ gives $\Gamma(1-s)\mathbb E U^{1+s}/[s(1+s)]$ by two integrations by parts. This yields the coefficient $3(4^s-1)(k+s)/(1+s)$ after multiplication by $b$ and division by $B_0$. The integral of $1/a$ is $c^{-1}(c/b)^s\pi/\sin(\pi s)$ by $t=cy/b$. The Gamma comparison for $l$ gives $I\ge B_0$, with $B_0 E_0=\Gamma(s)\Gamma(1-s)$. The tail powers give $T^{-s}(2/5)^j/(s+jk)$, with $c(2-0.707/2)(2/5)=9879/12500$. The small correction gives $(7/100)h^{1-s}/(1-s)$. Thus the stated sinc factors and the cost inequality have the required normalizations.

**Scalar replacements.** In the Euler product for $E_0$ the first four subtracted fractions are $s/f_j$ and the rest sum to at least $sk\int_6^\infty t^{-2}dt=sk/6$. All factors are positive. I checked the four log comparisons with rational series bounds through degree 21 at $1/3,1/9$. The geometric multiplier for the positive exponential tail is below $6/5$. The fourth degree Taylor truncation bounds the negative exponential from above. Both bases raised to power 32 are positive. The derivative of $F$ is negative since $9879/12500>8/25$, and its limit is $113/37500>0$. A negative prefactor of $H_*$ makes the comparison automatic. On the first half interval, $\mathrm{sinc}(s)\ge1-5s^2/3\ge1-s$ gives $\mathrm{sinc}(1-s)\ge s\ge s^2(3-2s)$. On the other half the cubic sine bound gives the claimed inequality directly. The coefficient of $4^s$ is at least $3/4-c/2>0$. For $s\le1/4$ the lower bound $(1-0.2231/4)/c$ exceeds $19/30+7/100$. For $s>1/4$, $F(1)=21863/75000<1/3$ and $M_*\ge2/3$. Thus the coefficient multiplying the upper bound for $E_0$ is positive after all the other replacements.

**Exact calculation.** The cleared denominator is positive and has degree 16. In the highest-degree term the degree-nine $d_0$ and degree-four $(1+u)(2+u)$ cancel against denominators. The two numerators have degrees at most 11 and 70, respectively, giving $16-9-4+11+70=84$. The other terms have lower degree. I checked the code's Newton recurrence and exact Fraction inputs. Running `python3 -B code/verify_pairing.py` matched `code/pairing_result.txt` byte for byte. Independently I multiplied the polynomial factors, using $f_j-s=j(1+w(j+s))$ and deriving the tail coefficient from $c$. The actual degree was 84. For monomial coefficients $a_i$ I formed
$$
 b_j=\sum_{0\le i\le\min(j,84)} a_i\binom{n-i}{j-i}.
$$
For both $n=84$ and $100$ the constant vanished and every other entry was positive, the smallest at $j=1$ equal to $371831328/25$. For $n=100$ the newline-delimited coefficient SHA-256 was `582d8bb038c35518ce80af5ac05464cf175615c2476c486aec4ebd33f5a6ec9c`, identical to the verifier. The substitution $X=s/(1-s)$ therefore gives strict positivity for every admissible order. No limit at either excluded endpoint is used.

## SOURCE_AND_HYPOTHESIS_CHECKS

* In `proof/covariance.tex` (blob `ad71c79f6a7d9f51d3033fca6318699820d52a4b`), the Gaussian mark mixture has factor $r_v^{-2s}$ relative to $J$. After the sender weight is bounded, the jump estimate thus has a positive factor proportional to $\lambda E(C)r_v^{2s}$. Set $q_s=6s/(4-s)$. By continuity choose $0<k<1/(4+4s)$ and $0<\epsilon_s<q_s$ so $\int P\,d\nu\le(q_s-\epsilon_s) B_0\le(q_s-\epsilon_s)I$. For every allowed $1\le R\le1+1/q_s$, the dissipation factor $1-(R-1)(q_s-\epsilon_s)$ is at least $\epsilon_s/q_s>0$, also at equality or when there are no extra proposals. The stated improvement and all three numerical examples follow by substitution.
* No later step uses the former contrast bound. For finite rate the proposal-gap smoothing argument gives an individual maximum. Dyadic time scaling preserves the rate cap and costs the summable power $2N-(d-2k)(p+1)/\sigma$. At any maximum reaching half the supremum, the shear derivative vanishes and dissipation bounds $r_v$ independently of rate. In the escape argument integration of an upper derivative bound from negative shear to zero provides the needed lower energy. The comparison of $n$ disjoint trimmed regions to the broad Gaussian contradicts $2k<1$ with $n$ chosen before passing to large rate. The diagonal exponent $\gamma=2k(p+1)<1$ ensures that the characteristic shell gain is summable. The time cutoff $r^\sigma$ gives exponent $(2N+1)\sigma-d(p+1)>0$. Tightness and the compact velocity cutoff yield strong spatial occupation compactness. The selected-flight construction can apply this projection bound to unrestricted conditional launches, since rescaling preserves the annular class and the bounded-velocity event only restricts the resulting measure. Bounded overlap of tubes and the conditional mass bound per cube keep the squared density norm uniform. Positivity of every limit and simultaneous strong convergence then force strictly positive common mass.
* In `../2026-12-13-characterization/proof/overlap.tex` (blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`), [O] uses starts at rest at $0,e_1$, a common rule and the joint law of the independent observation time uniform on $[1,2]$ and position then. Every binary rule tested there belongs to the class just treated. The resulting estimate is for the original local problem with measurable sender-even multipliers $|w|^{d+2s}K(t,x,v,v+w)$, bounded exterior values and the stated essential data norms. The classical convention includes locally uniform vanishing absolute paired small tails, fulfilled for local continuous first derivatives in time and position and two in velocity. No order-independent or dimension-independent Hölder exponent is asserted.
